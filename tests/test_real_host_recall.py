"""Discovery -> AIAgent -> final body -> post/error -> reload, with a live hole."""
import json
import sqlite3
import unittest
from types import SimpleNamespace
from unittest.mock import patch

import test_real_host_long_history_v3 as host
from test_recall import RecallLlm


@unittest.skipUnless(host.HOST_AVAILABLE and (host.HERMES_ROOT / "hermes_history_content.py").is_file(),
                     "requires streamed history plus bounded native search")
class _RealHostRecallFixture(unittest.TestCase):
    historical_image_bytes = 16 * 1024 * 1024
    tearDown = host.RealHostLongHistoryV3Tests.tearDown
    _agent = host.RealHostLongHistoryV3Tests._agent
    _continuity_status = host.RealHostLongHistoryV3Tests._continuity_status
    _diagnostics = host.RealHostLongHistoryV3Tests._diagnostics
    _acquire_without_relay = staticmethod(host.RealHostLongHistoryV3Tests._acquire_without_relay)

    def _prepare_index(self):
        host.RealHostLongHistoryV3Tests._prepare_index(self)
        service = host.plugins.get_plugin_manager()._get_plugin_service("hermes-continuity:canonical-source.v2")
        index = service.adapter.history_index
        if not getattr(index, "_recall_diagnostic_installed", False):
            original = index.read_recall
            def observed(*args, **kwargs):
                try:
                    return original(*args, **kwargs)
                except Exception as error:
                    self.validation_errors.append("recall:"+type(error).__name__+":"+str(error)[:160])
                    raise
            index.read_recall = observed
            index._recall_diagnostic_installed = True

    def setUp(self):
        host.RealHostLongHistoryV3Tests.setUp(self)
        if not hasattr(self.session_db, "search_history_matches"):
            self.tearDown()
            self.skipTest("requires bounded native search")
        self.session_db._execute_write(lambda connection: connection.execute(
            "UPDATE messages SET active=1,compacted=0 WHERE id IN "
            "(SELECT id FROM messages WHERE content LIKE '%bounded history 10')"))
        self.session_db.append_message("long-mouth", "user", "樱桃项目预算")
        self.session_db.append_message("long-mouth", "assistant", "12万元，尚未确认")
        self.llm = RecallLlm()


class RealHostRecallQualityTests(_RealHostRecallFixture):
    # The multi-query quality matrix uses normal historical images. The
    # separate giant-value path below retains its original 16-MiB fixture.
    historical_image_bytes = 65536

    def test_auxiliary_failure_reaches_final_body_and_settles_only_originals(self):
        config = self.home / "config.yaml"
        config.write_text(config.read_text().replace("        source_token_limit: 1000",
            "        source_token_limit: 1000\n        recall_auxiliary_enabled: true"))
        bodies = []

        def provider(request, *, on_first_delta=None):
            with host.relay_llm.provider_body_scope(request):
                bodies.append(request)
                return host._provider_response()

        async def auxiliary(_plugin_llm, messages, **kwargs):
            return await self.llm.acomplete(messages, **kwargs)

        with (
            patch.object(host.AIAgent, "_create_openai_client", lambda *_a, **_kw: SimpleNamespace()),
            patch.object(host.ssl_guard, "verify_ca_bundle_with_fallback", lambda: None),
            patch.object(host.model_metadata, "get_model_context_length", lambda *_a, **_kw: 128000),
            patch.object(host.context_compressor, "get_model_context_length", lambda *_a, **_kw: 128000),
            patch("agent.plugin_llm.PluginLlm.acomplete", new=auxiliary),
            patch.object(host.relay_runtime, "resolve_execution_context", lambda _sid: (None, None, None)),
            patch.object(host.relay_runtime.SESSION_COORDINATOR, "acquire_conversation",
                         side_effect=self._acquire_without_relay),
            patch.object(host.relay_runtime.SESSION_COORDINATOR, "finalize_conversation", lambda **_kw: None),
        ):
            for number, invalid in enumerate((True, False)):
                self.llm = RecallLlm(invalid_id=invalid)
                host.plugins.discover_plugins()
                self._prepare_index()
                agent = self._agent()
                self.agents.append(agent)
                agent._interruptible_streaming_api_call = provider
                result = agent.run_conversation("之前樱桃项目的预算定了吗？",
                    conversation_history=[], task_id=f"assisted-{number}")
                self.assertEqual(result["final_response"], "long-history answer")
                self.assertEqual(self.llm.calls, ["thread_continuity_recall_query", "thread_continuity_recall_summary"])
                body = repr(bodies[-1])
                self.assertIn("12万元", body, self._diagnostics())
                self.assertEqual("semantic selection unconfirmed" in body, invalid)
                self.assertEqual("樱桃项目预算12万元" in body, not invalid)
                self.assertNotIn("invented-id", body)
                ledger = next((self.home / "plugin-data").glob("*/continuity.sqlite3"))
                with sqlite3.connect(ledger) as connection:
                    rows = connection.execute("SELECT status,source_ids_json,hashes_json FROM continuity_receipts").fetchall()
                    self.assertEqual(connection.execute("SELECT COUNT(*) FROM continuity_checkpoints_v3").fetchone()[0], 0)
                self.assertEqual(len(rows), number+1, self._diagnostics())
                self.assertTrue(all(row[0] == "delivered_recall" for row in rows))
                self.assertNotIn("12万元", repr(rows))
                self.assertNotIn("invented-id", repr(rows))
                host.plugins._reset_plugin_managers_for_tests()
                host.hermes_config._config_cache = None

    def test_recall_improvements_reach_final_body_and_body_free_settlement(self):
        original = ("Chrysanthemum parcel was ready at the south desk. "
                    + "The note already recorded each checked label. " * 5
                    + "Only bring proof of collection.")
        for human, answer in ((original, "Got it."), ("南市霜影", "周四下午三点，南馆取。"),
                              ("豆青折伞", "林舟送的，不是工单附件。"),
                              ("Rivo 班船换班通知", "Rivo 班船改到周四。")):
            self.session_db.append_message("long-mouth", "user", human)
            self.session_db.append_message("long-mouth", "assistant", answer)
        bodies = []
        def provider(request, *, on_first_delta=None):
            with host.relay_llm.provider_body_scope(request):
                bodies.append(request)
                return host._provider_response()
        with (
            patch.object(host.AIAgent, "_create_openai_client", lambda *_a, **_kw: SimpleNamespace()),
            patch.object(host.ssl_guard, "verify_ca_bundle_with_fallback", lambda: None),
            patch.object(host.model_metadata, "get_model_context_length", lambda *_a, **_kw: 128000),
            patch.object(host.context_compressor, "get_model_context_length", lambda *_a, **_kw: 128000),
            patch("agent.plugin_llm.PluginLlm.acomplete", side_effect=AssertionError("no recall auxiliary")),
            patch.object(host.relay_runtime, "resolve_execution_context", lambda _sid: (None, None, None)),
            patch.object(host.relay_runtime.SESSION_COORDINATOR, "acquire_conversation",
                         side_effect=self._acquire_without_relay),
            patch.object(host.relay_runtime.SESSION_COORDINATOR, "finalize_conversation", lambda **_kw: None),
        ):
            for number, (question, previous, expected) in enumerate((
                ("Where is the chrysanthemum parcel?", "", original),
                ("那台届时几点、去哪儿取？", "我预订的是南市的霜影那台。", "周四下午三点，南馆取。"),
                ("先放下 AA-123，我改问豆青折伞，它是谁送的？", "工单 AA-123", "林舟送的"),
                ("Rivo 要调整班船了，大家都觉得他们太草率。", "", "Rivo 班船改到周四。"),
            )):
                host.plugins.discover_plugins()
                self._prepare_index()
                agent = self._agent()
                self.agents.append(agent)
                agent._interruptible_streaming_api_call = provider
                history = ([{"role": "user", "content": previous},
                            {"role": "assistant", "content": "接着说。"}] if previous else [])
                result = agent.run_conversation(question, conversation_history=history, task_id=f"improvement-{number}")
                self.assertEqual(result["final_response"], "long-history answer")
                self.assertIn(expected, repr(bodies[-1]), self._diagnostics())
                self.assertIn("record_time=", repr(bodies[-1]))
                self.assertNotIn("data:image/", repr(bodies[-1]))
                ledger = next((self.home / "plugin-data").glob("*/continuity.sqlite3"))
                with sqlite3.connect(ledger) as connection:
                    receipts = connection.execute("SELECT status,hashes_json FROM continuity_receipts").fetchall()
                self.assertEqual(len(receipts), number+1, self._diagnostics())
                self.assertTrue(all(r[0] == "delivered_recall" for r in receipts))
                self.assertNotIn(expected, repr(receipts))
                host.plugins._reset_plugin_managers_for_tests()
                host.hermes_config._config_cache = None


class RealHostRecallTests(_RealHostRecallFixture):
    def test_real_entrypoint_recall_settlement_reload_and_provider_error(self):
        bodies = []
        def provider(request, *, on_first_delta=None):
            with host.relay_llm.provider_body_scope(request):
                bodies.append(request)
                return host._provider_response()

        async def auxiliary(_plugin_llm, messages, **kwargs):
            return await self.llm.acomplete(messages, **kwargs)

        with (
            patch.object(host.AIAgent, "_create_openai_client", lambda *_a, **_kw: SimpleNamespace()),
            patch.object(host.ssl_guard, "verify_ca_bundle_with_fallback", lambda: None),
            patch.object(host.model_metadata, "get_model_context_length", lambda *_a, **_kw: 128000),
            patch.object(host.context_compressor, "get_model_context_length", lambda *_a, **_kw: 128000),
            patch("agent.plugin_llm.PluginLlm.acomplete", new=auxiliary),
            patch.object(host.relay_runtime, "resolve_execution_context", lambda _sid: (None, None, None)),
            patch.object(host.relay_runtime.SESSION_COORDINATOR, "acquire_conversation",
                         side_effect=self._acquire_without_relay),
            patch.object(host.relay_runtime.SESSION_COORDINATOR, "finalize_conversation", lambda **_kw: None),
        ):
            for number in range(2):
                host.plugins.discover_plugins()
                self._prepare_index()
                agent = self._agent()
                self.agents.append(agent)
                agent._interruptible_streaming_api_call = provider
                result = agent.run_conversation("之前樱桃项目的预算定了吗？",
                    conversation_history=[], task_id=f"recall-{number}")
                self.assertEqual(result["final_response"], "long-history answer")
                self.assertEqual(self.last_bundle["source"]["error"], "foreground_group_limit_exceeded")
                self.assertEqual(repr(bodies[-1]).count(host.CONTINUITY_MARKER), 1, self._diagnostics())
                self.assertIn("12万元", repr(bodies[-1]))
                self.assertNotIn("data:image/", repr(bodies[-1]))
                ledger = next((self.home / "plugin-data").glob("*/continuity.sqlite3"))
                with sqlite3.connect(ledger) as connection:
                    receipts = connection.execute("SELECT status,hashes_json FROM continuity_receipts").fetchall()
                    self.assertEqual(len(receipts), number+1)
                    self.assertTrue(all(row[0] == "delivered_recall" for row in receipts), self._diagnostics())
                    self.assertTrue(all("recall_source_sha256" in json.loads(row[1]) for row in receipts))
                    self.assertNotIn("12万元", repr(receipts))
                    self.assertEqual(connection.execute("SELECT COUNT(*) FROM continuity_checkpoints_v3").fetchone()[0], 0)
                if number == 0:
                    host.plugins._reset_plugin_managers_for_tests()
                    host.hermes_config._config_cache = None
            for number in range(40):
                self.session_db.append_message("long-mouth", "user", "ZK7 电池更换步骤")
                self.session_db.append_message("long-mouth", "assistant", "先关闭电源。")
            self.session_db.append_message("long-mouth", "user", "镜头保修期")
            self.session_db.append_message("long-mouth", "assistant", "保修三年。")
            self._prepare_index()
            agent = self._agent()
            self.agents.append(agent)
            agent._interruptible_streaming_api_call = provider
            result = agent.run_conversation("它的镜头保修期是多久？", conversation_history=[
                {"role": "user", "content": "ZK7 电池更换步骤"},
                {"role": "assistant", "content": "接着说。"}], task_id="current-question-priority")
            self.assertEqual(result["final_response"], "long-history answer")
            self.assertIn("保修三年", repr(bodies[-1]), self._diagnostics())
            self.assertIn("an old assistant inference is not human confirmation", repr(bodies[-1]))
            self.assertEqual(host._sqlite_count(ledger, "continuity_receipts"), 3)
            # Real discovery + run_conversation, including persisted user rows,
            # must consume the same page receipt after manager reload.
            for number in range(7):
                for offset, role in enumerate(("user", "assistant")):
                    self.session_db.append_message("long-mouth", role, f"calendar-topic-{number}",
                        timestamp=1785628800+number*86400+offset)
            history = []
            for number, question in enumerate(("回顾2026年8月的聊天", "继续回顾")):
                host.plugins.discover_plugins()
                self._prepare_index()
                agent = self._agent()
                self.agents.append(agent)
                agent._interruptible_streaming_api_call = provider
                result = agent.run_conversation(question, conversation_history=history,
                                                task_id=f"timeline-{number}")
                self.assertEqual(result["final_response"], "long-history answer")
                expected = range(4) if number == 0 else range(4, 7)
                omitted = range(4, 7) if number == 0 else range(4)
                for item in expected:
                    self.assertIn(f"calendar-topic-{item}", repr(bodies[-1]))
                for item in omitted:
                    self.assertNotIn(f"calendar-topic-{item}", repr(bodies[-1]))
                with sqlite3.connect(ledger) as connection:
                    rows = connection.execute(
                        "SELECT status,hashes_json,counts_json FROM continuity_receipts ORDER BY recorded_at").fetchall()
                self.assertEqual(len(rows), number+4, self._diagnostics())
                self.assertEqual(rows[-1][0], "delivered_recall", self._diagnostics())
                self.assertEqual(json.loads(rows[-1][2])["timeline_more"], 1-number)
                self.assertIn("timeline_context_sha256", json.loads(rows[-1][1]))
                self.assertNotIn("calendar-topic-", repr(rows))
                history = result["messages"]
                if number == 0:
                    host.plugins._reset_plugin_managers_for_tests()
                    host.hermes_config._config_cache = None
            def failing(request, *, on_first_delta=None):
                with host.relay_llm.provider_body_scope(request):
                    raise RuntimeError("synthetic recall provider failure")
            self._prepare_index()
            agent = self._agent()
            self.agents.append(agent)
            agent._interruptible_streaming_api_call = failing
            result = agent.run_conversation("樱桃项目预算", conversation_history=[], task_id="recall-error")
            self.assertFalse(result["completed"])
            self.assertEqual(host._sqlite_count(ledger, "continuity_receipts"), 5)
            self.assertEqual(self.llm.calls, [])
