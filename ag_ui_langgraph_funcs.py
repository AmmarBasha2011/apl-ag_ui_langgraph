"""مولّد تلقائياً — مكتبة ag_ui_langgraph لـ APL.

مكتبة ag_ui_langgraph للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ag_ui_langgraph، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AG_UI_LANGGRAPH_FUNCS = {
    "اج_وي_لانجراف_أنواع_أساس_لانج_جراف_بلاتفورم_ميساج": "ag_ui_langgraph.types.BaseLangGraphPlatformMessage",
    "اج_وي_لانجراف_أنواع_بريديكت_حالة_تول": "ag_ui_langgraph.types.PredictStateTool",
    "اج_وي_لانجراف_أنواع_تول_استدعاء": "ag_ui_langgraph.types.ToolCall",
    "اج_وي_لانجراف_أنواع_ثينكينج_بروسيس": "ag_ui_langgraph.types.ThinkingProcess",
    "اج_وي_لانجراف_أنواع_ستشيما_مفاتيح": "ag_ui_langgraph.types.SchemaKeys",
    "اج_وي_لانجراف_أنواع_شغّل_ميتاداتا": "ag_ui_langgraph.types.RunMetadata",
    "اج_وي_لانجراف_أنواع_كوستوم_يفينت_ناميس": "ag_ui_langgraph.types.CustomEventNames",
    "اج_وي_لانجراف_أنواع_لانج_جراف_بلاتفورم_اكتيون_يكسيكوتيون_ميساج": "ag_ui_langgraph.types.LangGraphPlatformActionExecutionMessage",
    "اج_وي_لانجراف_أنواع_لانج_جراف_بلاتفورم_نتيجة_ميساج": "ag_ui_langgraph.types.LangGraphPlatformResultMessage",
    "اج_وي_لانجراف_أنواع_لانج_جراف_ريسونينج": "ag_ui_langgraph.types.LangGraphReasoning",
    "اج_وي_لانجراف_أنواع_لانج_جراف_يفينت_أنواع": "ag_ui_langgraph.types.LangGraphEventTypes",
    "اج_وي_لانجراف_أنواع_ميساج_ين_بروجريس": "ag_ui_langgraph.types.MessageInProgress",
    "اج_وي_لانجراف_ا_2_وي_تول_جلب_ا_2_وي_تولس": "ag_ui_langgraph.a2ui_tool.get_a2ui_tools",
    "اج_وي_لانجراف_اجينت_أغلق_لان_ستيبس": "ag_ui_langgraph.agent.close_lane_steps",
    "اج_وي_لانجراف_اجينت_بريباريد_تدفق": "ag_ui_langgraph.agent.PreparedStream",
    "اج_وي_لانجراف_اجينت_خطأ_افتح_سوباجينتس": "ag_ui_langgraph.agent.error_open_subagents",
    "اج_وي_لانجراف_اجينت_درين_سوباجينتس": "ag_ui_langgraph.agent.drain_subagents",
    "اج_وي_لانجراف_اجينت_ديريف_سوباجينت_كونتيكست": "ag_ui_langgraph.agent.derive_subagent_context",
    "اج_وي_لانجراف_اجينت_ريكونسيل_سوباجينتس": "ag_ui_langgraph.agent.reconcile_subagents",
    "اج_وي_لانجراف_اجينت_سوباجينت_كونتيكست": "ag_ui_langgraph.agent.SubagentContext",
    "اج_وي_لانجراف_اجينت_فرّغ_جسون_ساف": "ag_ui_langgraph.agent.dump_json_safe",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت": "ag_ui_langgraph.agent.LangGraphAgent",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_امسح_ميساج_ين_بروجريس": "ag_ui_langgraph.agent.LangGraphAgent.clear_message_in_progress",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_بدء_ستيب": "ag_ui_langgraph.agent.LangGraphAgent.start_step",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_بريبار_تدفق": "ag_ui_langgraph.agent.LangGraphAgent.prepare_stream",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_بريبار_ريجينيرات_تدفق": "ag_ui_langgraph.agent.LangGraphAgent.prepare_regenerate_stream",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_جلب_تدفق_كوارجس": "ag_ui_langgraph.agent.LangGraphAgent.get_stream_kwargs",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_جلب_تشيكبوينت_قبل_ميساج": "ag_ui_langgraph.agent.LangGraphAgent.get_checkpoint_before_message",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_جلب_حالة_اند_ميساجيس_سنابشوتس": "ag_ui_langgraph.agent.LangGraphAgent.get_state_and_messages_snapshots",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_جلب_حالة_سنابشوت": "ag_ui_langgraph.agent.LangGraphAgent.get_state_snapshot",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_جلب_ستشيما_مفاتيح": "ag_ui_langgraph.agent.LangGraphAgent.get_schema_keys",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_جلب_كابابيليتيس": "ag_ui_langgraph.agent.LangGraphAgent.get_capabilities",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_جلب_ميساج_ين_بروجريس": "ag_ui_langgraph.agent.LangGraphAgent.get_message_in_progress",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_شغّل": "ag_ui_langgraph.agent.LangGraphAgent.run",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_ضبط_ميساج_ين_بروجريس": "ag_ui_langgraph.agent.LangGraphAgent.set_message_in_progress",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_كلون": "ag_ui_langgraph.agent.LangGraphAgent.clone",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_لانجراف_افتراضي_ميرج_حالة": "ag_ui_langgraph.agent.LangGraphAgent.langgraph_default_merge_state",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_نهاية_ستيب": "ag_ui_langgraph.agent.LangGraphAgent.end_step",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_هاندل_ريسونينج_يفينت": "ag_ui_langgraph.agent.LangGraphAgent.handle_reasoning_event",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_هاندل_نود_تشانج": "ag_ui_langgraph.agent.LangGraphAgent.handle_node_change",
    "اج_وي_لانجراف_اجينت_لانج_جراف_اجينت_يملك_أي_ميساج_ين_بروجريس": "ag_ui_langgraph.agent.LangGraphAgent.has_any_message_in_progress",
    "اج_وي_لانجراف_شغّل_جويدانك_إنشاء_لانجراف_اجينت": "ag_ui_langgraph.run_guidance.create_langgraph_agent",
    "اج_وي_لانجراف_شغّل_جويدانك_شغّل_جويدانك_اجينت_ميكسين": "ag_ui_langgraph.run_guidance.RunGuidanceAgentMixin",
    "اج_وي_لانجراف_شغّل_جويدانك_شغّل_جويدانك_اجينت_ميكسين_جلب_حالة_اند_ميساجيس_سنابشوتس": "ag_ui_langgraph.run_guidance.RunGuidanceAgentMixin.get_state_and_messages_snapshots",
    "اج_وي_لانجراف_شغّل_جويدانك_شغّل_جويدانك_اجينت_ميكسين_جلب_حالة_سنابشوت": "ag_ui_langgraph.run_guidance.RunGuidanceAgentMixin.get_state_snapshot",
    "اج_وي_لانجراف_شغّل_جويدانك_شغّل_جويدانك_اجينت_ميكسين_جلب_كابابيليتيس": "ag_ui_langgraph.run_guidance.RunGuidanceAgentMixin.get_capabilities",
    "اج_وي_لانجراف_شغّل_جويدانك_شغّل_جويدانك_اجينت_ميكسين_شغّل": "ag_ui_langgraph.run_guidance.RunGuidanceAgentMixin.run",
    "اج_وي_لانجراف_شغّل_جويدانك_شغّل_جويدانك_ميدليوار": "ag_ui_langgraph.run_guidance.RunGuidanceMiddleware",
    "اج_وي_لانجراف_شغّل_جويدانك_شغّل_جويدانك_ميدليوار_اوراب_موديل_استدعاء": "ag_ui_langgraph.run_guidance.RunGuidanceMiddleware.awrap_model_call",
    "اج_وي_لانجراف_شغّل_جويدانك_شغّل_جويدانك_ميدليوار_وراب_موديل_استدعاء": "ag_ui_langgraph.run_guidance.RunGuidanceMiddleware.wrap_model_call",
    "اج_وي_لانجراف_ميدليواريس_حالة_ستريمينج_حالة_ستريمينج_ميدليوار": "ag_ui_langgraph.middlewares.state_streaming.StateStreamingMiddleware",
    "اج_وي_لانجراف_ميدليواريس_حالة_ستريمينج_حالة_ستريمينج_ميدليوار_اوراب_موديل_استدعاء": "ag_ui_langgraph.middlewares.state_streaming.StateStreamingMiddleware.awrap_model_call",
    "اج_وي_لانجراف_ميدليواريس_حالة_ستريمينج_حالة_ستريمينج_ميدليوار_وراب_موديل_استدعاء": "ag_ui_langgraph.middlewares.state_streaming.StateStreamingMiddleware.wrap_model_call",
    "اج_وي_لانجراف_ميدليواريس_حالة_ستريمينج_حالة_عنصر": "ag_ui_langgraph.middlewares.state_streaming.StateItem",
    "اج_وي_لانجراف_وتيلس_اجوي_ميساجيس_إلى_لانجتشين": "ag_ui_langgraph.utils.agui_messages_to_langchain",
    "اج_وي_لانجراف_وتيلس_جسون_ساف_سترينجيفي": "ag_ui_langgraph.utils.json_safe_stringify",
    "اج_وي_لانجراف_وتيلس_جلب_تدفق_بيلود_ينبوت": "ag_ui_langgraph.utils.get_stream_payload_input",
    "اج_وي_لانجراف_وتيلس_ريسولف_ريسونينج_كونتينت": "ag_ui_langgraph.utils.resolve_reasoning_content",
    "اج_وي_لانجراف_وتيلس_ريسولف_ميساج_كونتينت": "ag_ui_langgraph.utils.resolve_message_content",
    "اج_وي_لانجراف_وتيلس_ريسولف_ينكريبتيد_ريسونينج_كونتينت": "ag_ui_langgraph.utils.resolve_encrypted_reasoning_content",
    "اج_وي_لانجراف_وتيلس_سترينجيفي_يف_نيديد": "ag_ui_langgraph.utils.stringify_if_needed",
    "اج_وي_لانجراف_وتيلس_سطّح_وسير_كونتينت": "ag_ui_langgraph.utils.flatten_user_content",
    "اج_وي_لانجراف_وتيلس_صفّي_وبجيكت_حسب_ستشيما_مفاتيح": "ag_ui_langgraph.utils.filter_object_by_schema_keys",
    "اج_وي_لانجراف_وتيلس_كاميل_إلى_سناك": "ag_ui_langgraph.utils.camel_to_snake",
    "اج_وي_لانجراف_وتيلس_كونفيرت_اجوي_مولتيمودال_إلى_لانجتشين": "ag_ui_langgraph.utils.convert_agui_multimodal_to_langchain",
    "اج_وي_لانجراف_وتيلس_كونفيرت_لانجتشين_مولتيمودال_إلى_اجوي": "ag_ui_langgraph.utils.convert_langchain_multimodal_to_agui",
    "اج_وي_لانجراف_وتيلس_لانجتشين_ميساجيس_إلى_اجوي": "ag_ui_langgraph.utils.langchain_messages_to_agui",
    "اج_وي_لانجراف_وتيلس_ماك_جسون_ساف": "ag_ui_langgraph.utils.make_json_safe",
    "اج_وي_لانجراف_وتيلس_نورماليز_تول_كونتينت": "ag_ui_langgraph.utils.normalize_tool_content",
    "اج_وي_لانجراف_ينتيروبتس_لج_ينتيروبت_إلى_اجوي": "ag_ui_langgraph.interrupts.lg_interrupt_to_agui",
    "اج_وي_لانجراف_ينتيروبتس_لج_ينتيروبتس_إلى_اجوي": "ag_ui_langgraph.interrupts.lg_interrupts_to_agui",
    "اج_وي_لانجراف_يندبوينت_أضف_لانجراف_فاستابي_يندبوينت": "ag_ui_langgraph.endpoint.add_langgraph_fastapi_endpoint",
}

AG_UI_LANGGRAPH_CONSTS = {
    "اج_وي_لانجراف_A2UI_وبيراتيونس_KEY": "ag_ui_langgraph.A2UI_OPERATIONS_KEY",
    "اج_وي_لانجراف_BASIC_كاتالوج_ID": "ag_ui_langgraph.BASIC_CATALOG_ID",
    "اج_وي_لانجراف_ا_2_وي_تول_A2UI_وبيراتيونس_KEY": "ag_ui_langgraph.a2ui_tool.A2UI_OPERATIONS_KEY",
    "اج_وي_لانجراف_ا_2_وي_تول_BASIC_كاتالوج_ID": "ag_ui_langgraph.a2ui_tool.BASIC_CATALOG_ID",
    "اج_وي_لانجراف_ا_2_وي_تول_ريندير_A2UI_TOOL_NAME": "ag_ui_langgraph.a2ui_tool.RENDER_A2UI_TOOL_NAME",
    "اج_وي_لانجراف_اجينت_ROOT_سوبجراف_NAME": "ag_ui_langgraph.agent.ROOT_SUBGRAPH_NAME",
    "اج_وي_لانجراف_اجينت_افتراضي_ريسوم_سينتينيل_MAP": "ag_ui_langgraph.agent.DEFAULT_RESUME_SENTINEL_MAP",
    "اج_وي_لانجراف_اجينت_افتراضي_ريسوم_سينتينيل_كانسيليد": "ag_ui_langgraph.agent.DEFAULT_RESUME_SENTINEL_CANCELLED",
    "اج_وي_لانجراف_اجينت_بروتوكول_فيرسيون": "ag_ui_langgraph.agent.PROTOCOL_VERSION",
    "اج_وي_لانجراف_اجينت_سوباجينت_فيسيبيليتي_اتريبوتيد": "ag_ui_langgraph.agent.SUBAGENT_VISIBILITY_ATTRIBUTED",
    "اج_وي_لانجراف_اجينت_سوباجينت_فيسيبيليتي_هيدين": "ag_ui_langgraph.agent.SUBAGENT_VISIBILITY_HIDDEN",
    "اج_وي_لانجراف_اجينت_سوباجينت_فيسيبيليتي_ينلين": "ag_ui_langgraph.agent.SUBAGENT_VISIBILITY_INLINE",
    "اج_وي_لانجراف_سوباجينت_فيسيبيليتي_اتريبوتيد": "ag_ui_langgraph.SUBAGENT_VISIBILITY_ATTRIBUTED",
    "اج_وي_لانجراف_سوباجينت_فيسيبيليتي_هيدين": "ag_ui_langgraph.SUBAGENT_VISIBILITY_HIDDEN",
    "اج_وي_لانجراف_سوباجينت_فيسيبيليتي_ينلين": "ag_ui_langgraph.SUBAGENT_VISIBILITY_INLINE",
    "اج_وي_لانجراف_وتيلس_AG_UI_ميساج_KEY": "ag_ui_langgraph.utils.AG_UI_MESSAGE_KEY",
    "اج_وي_لانجراف_وتيلس_TYPE_تشيكينج": "ag_ui_langgraph.utils.TYPE_CHECKING",
    "اج_وي_لانجراف_ينتيروبتس_افتراضي_ريسوم_سينتينيل_MAP": "ag_ui_langgraph.interrupts.DEFAULT_RESUME_SENTINEL_MAP",
    "اج_وي_لانجراف_ينتيروبتس_افتراضي_ريسوم_سينتينيل_كانسيليد": "ag_ui_langgraph.interrupts.DEFAULT_RESUME_SENTINEL_CANCELLED",
}

IMPORT_MODULES = ['ag_ui_langgraph', 'ag_ui_langgraph.a2ui_tool', 'ag_ui_langgraph.agent', 'ag_ui_langgraph.endpoint', 'ag_ui_langgraph.interrupts', 'ag_ui_langgraph.middlewares.state_streaming', 'ag_ui_langgraph.run_guidance', 'ag_ui_langgraph.types', 'ag_ui_langgraph.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ag_ui_langgraph)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AG_UI_LANGGRAPH_HELP = [
    "# ag_ui_langgraph - مكتبة ag_ui_langgraph للغة APL",
]

_AG_UI_LANGGRAPH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ag_ui_langgraph_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AG_UI_LANGGRAPH_CONSTS:
        return AG_UI_LANGGRAPH_CONSTS[word]
    if word in AG_UI_LANGGRAPH_FUNCS:
        return AG_UI_LANGGRAPH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AG_UI_LANGGRAPH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AG_UI_LANGGRAPH_TOKEN.sub(_ag_ui_langgraph_replace, text)
