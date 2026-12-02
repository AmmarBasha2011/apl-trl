"""مولّد تلقائياً — مكتبة trl لـ APL.

التعلم المعزز للنماذج اللغوية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية trl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRL_FUNCS = {
    "تعلم_معزز_ترينير_موديل_إعداد_موديل_إعداد": "trl.trainer.model_config.ModelConfig",
    "تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت": "trl.generation.async_vllm_client.AsyncVLLMClient",
    "تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_انتظار_فور_سيرفير_ريدي": "trl.generation.async_vllm_client.AsyncVLLMClient.wait_for_server_ready",
    "تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_باوس": "trl.generation.async_vllm_client.AsyncVLLMClient.pause",
    "تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_بدء_ويغت_حدّث": "trl.generation.async_vllm_client.AsyncVLLMClient.start_weight_update",
    "تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_جلب_أقصى_موديل_طول": "trl.generation.async_vllm_client.AsyncVLLMClient.get_max_model_len",
    "تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_جلب_دتيب": "trl.generation.async_vllm_client.AsyncVLLMClient.get_dtype",
    "تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_جلب_سيرفير_معلومات": "trl.generation.async_vllm_client.AsyncVLLMClient.get_server_info",
    "تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_جلب_ورلد_حجم": "trl.generation.async_vllm_client.AsyncVLLMClient.get_world_size",
    "تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_حدّث_ويغتس": "trl.generation.async_vllm_client.AsyncVLLMClient.update_weights",
    "تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_حمّل_لورا_ادابتير": "trl.generation.async_vllm_client.AsyncVLLMClient.load_lora_adapter",
    "تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_ريسوم": "trl.generation.async_vllm_client.AsyncVLLMClient.resume",
    "تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_فينيش_ويغت_حدّث": "trl.generation.async_vllm_client.AsyncVLLMClient.finish_weight_update",
    "تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_ونلود_لورا_ادابتير": "trl.generation.async_vllm_client.AsyncVLLMClient.unload_lora_adapter",
    "تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_ينيت_ويغت_ترانسفير_ينجين": "trl.generation.async_vllm_client.AsyncVLLMClient.init_weight_transfer_engine",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت": "trl.generation.vllm_client.VLLMClient",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_أغلق_كومونيكاتور": "trl.generation.vllm_client.VLLMClient.close_communicator",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_تشات": "trl.generation.vllm_client.VLLMClient.chat",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_تشيك_سيرفير": "trl.generation.vllm_client.VLLMClient.check_server",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_جلب_تسلسل_لوجبروبس": "trl.generation.vllm_client.VLLMClient.get_sequence_logprobs",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_جلب_سيرفير_معلومات": "trl.generation.vllm_client.VLLMClient.get_server_info",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_جلب_ورلد_حجم": "trl.generation.vllm_client.VLLMClient.get_world_size",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_جينيرات": "trl.generation.vllm_client.VLLMClient.generate",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_حدّث_موديل_بارامس": "trl.generation.vllm_client.VLLMClient.update_model_params",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_حدّث_ناميد_بارام": "trl.generation.vllm_client.VLLMClient.update_named_param",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_حدّث_ناميد_بارامس": "trl.generation.vllm_client.VLLMClient.update_named_params",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_ريسيت_بريفيكس_ذاكرة_مؤقتة": "trl.generation.vllm_client.VLLMClient.reset_prefix_cache",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_ويغت_حدّث": "trl.generation.vllm_client.VLLMClient.weight_update",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_يماج_فيتوريس": "trl.generation.vllm_client.VLLMClient.image_features",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_ينيت_كومونيكاتور": "trl.generation.vllm_client.VLLMClient.init_communicator",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_إلى_وبيني_ميساجيس": "trl.generation.vllm_client.to_openai_messages",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_بارس_جينيرات_لوجبروبس": "trl.generation.vllm_client.parse_generate_logprobs",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_بارس_لوجبروبس": "trl.generation.vllm_client.parse_logprobs",
    "تعلم_معزز_جينيراتيون_فلم_كلينت_بيل_إلى_أساس_64": "trl.generation.vllm_client.pil_to_base64",
    "تعلم_معزز_جينيراتيون_ويغت_ترانسفير_ويغت_ترانسفير_كلينت": "trl.generation.weight_transfer.WeightTransferClient",
    "تعلم_معزز_جينيراتيون_ويغت_ترانسفير_ويغت_ترانسفير_كلينت_باوس": "trl.generation.weight_transfer.WeightTransferClient.pause",
    "تعلم_معزز_جينيراتيون_ويغت_ترانسفير_ويغت_ترانسفير_كلينت_ديستروي": "trl.generation.weight_transfer.WeightTransferClient.destroy",
    "تعلم_معزز_جينيراتيون_ويغت_ترانسفير_ويغت_ترانسفير_كلينت_ريسوم": "trl.generation.weight_transfer.WeightTransferClient.resume",
    "تعلم_معزز_جينيراتيون_ويغت_ترانسفير_ويغت_ترانسفير_كلينت_سيند_ويغتس": "trl.generation.weight_transfer.WeightTransferClient.send_weights",
    "تعلم_معزز_جينيراتيون_ويغت_ترانسفير_ويغت_ترانسفير_كلينت_ينيت_ويغت_ترانسفير": "trl.generation.weight_transfer.WeightTransferClient.init_weight_transfer",
    "تعلم_معزز_ديستريبوتيد_ديستريبوتيد_باكيند": "trl.distributed.DistributedBackend",
    "تعلم_معزز_ديستريبوتيد_ديستريبوتيد_باكيند_جاثير_بارامس": "trl.distributed.DistributedBackend.gather_params",
    "تعلم_معزز_ديستريبوتيد_ديستريبوتيد_باكيند_سومون_فول_بارامس": "trl.distributed.DistributedBackend.summon_full_params",
    "تعلم_معزز_ريواردس_اكوراسي_ريواردس_اكوراسي_ريوارد": "trl.rewards.accuracy_rewards.accuracy_reward",
    "تعلم_معزز_ريواردس_اكوراسي_ريواردس_جلب_كوسين_سكاليد_ريوارد": "trl.rewards.accuracy_rewards.get_cosine_scaled_reward",
    "تعلم_معزز_ريواردس_اكوراسي_ريواردس_ريسونينج_اكوراسي_ريوارد": "trl.rewards.accuracy_rewards.reasoning_accuracy_reward",
    "تعلم_معزز_ريواردس_فورمات_ريواردس_ثينك_فورمات_ريوارد": "trl.rewards.format_rewards.think_format_reward",
    "تعلم_معزز_ريواردس_وثير_ريواردس_جلب_ريبيتيتيون_بينالتي_ريوارد": "trl.rewards.other_rewards.get_repetition_penalty_reward",
    "تعلم_معزز_ريواردس_وثير_ريواردس_جلب_سوفت_وفيرلونج_بونيشمينت": "trl.rewards.other_rewards.get_soft_overlong_punishment",
    "تعلم_معزز_سكريبتس_جربو_GRPO_سكريبت_ارجومينتس": "trl.scripts.grpo.GRPOScriptArguments",
    "تعلم_معزز_سكريبتس_جربو_ماك_بارسير": "trl.scripts.grpo.make_parser",
    "تعلم_معزز_سكريبتس_جربو_مين": "trl.scripts.grpo.main",
    "تعلم_معزز_سكريبتس_دبو_ماك_بارسير": "trl.scripts.dpo.make_parser",
    "تعلم_معزز_سكريبتس_دبو_مين": "trl.scripts.dpo.main",
    "تعلم_معزز_سكريبتس_ديستيلاتيون_ماك_بارسير": "trl.scripts.distillation.make_parser",
    "تعلم_معزز_سكريبتس_ديستيلاتيون_مين": "trl.scripts.distillation.main",
    "تعلم_معزز_سكريبتس_رلو_RLOO_سكريبت_ارجومينتس": "trl.scripts.rloo.RLOOScriptArguments",
    "تعلم_معزز_سكريبتس_رلو_ماك_بارسير": "trl.scripts.rloo.make_parser",
    "تعلم_معزز_سكريبتس_رلو_مين": "trl.scripts.rloo.main",
    "تعلم_معزز_سكريبتس_ريوارد_ماك_بارسير": "trl.scripts.reward.make_parser",
    "تعلم_معزز_سكريبتس_ريوارد_مين": "trl.scripts.reward.main",
    "تعلم_معزز_سكريبتس_سفت_ماك_بارسير": "trl.scripts.sft.make_parser",
    "تعلم_معزز_سكريبتس_سفت_مين": "trl.scripts.sft.main",
    "تعلم_معزز_سكريبتس_فلم_سيرف_بويلد_كوماند": "trl.scripts.vllm_serve.build_command",
    "تعلم_معزز_سكريبتس_فلم_سيرف_سكريبت_ارجومينتس": "trl.scripts.vllm_serve.ScriptArguments",
    "تعلم_معزز_سكريبتس_فلم_سيرف_ماك_بارسير": "trl.scripts.vllm_serve.make_parser",
    "تعلم_معزز_سكريبتس_فلم_سيرف_مين": "trl.scripts.vllm_serve.main",
    "تعلم_معزز_سكريبتس_كتو_ماك_بارسير": "trl.scripts.kto.make_parser",
    "تعلم_معزز_سكريبتس_كتو_مين": "trl.scripts.kto.main",
    "تعلم_معزز_سكريبتس_وتيلس_ترل_بارسير": "trl.scripts.utils.TrlParser",
    "تعلم_معزز_سكريبتس_وتيلس_ترل_بارسير_بارس_ارجس_اند_إعداد": "trl.scripts.utils.TrlParser.parse_args_and_config",
    "تعلم_معزز_سكريبتس_وتيلس_ترل_بارسير_ضبط_ديفاولتس_ويث_إعداد": "trl.scripts.utils.TrlParser.set_defaults_with_config",
    "تعلم_معزز_سكريبتس_وتيلس_جلب_جيت_كوميت_هاش": "trl.scripts.utils.get_git_commit_hash",
    "تعلم_معزز_سكريبتس_وتيلس_جلب_داتاسيت": "trl.scripts.utils.get_dataset",
    "تعلم_معزز_سكريبتس_وتيلس_داتاسيت_إعداد": "trl.scripts.utils.DatasetConfig",
    "تعلم_معزز_سكريبتس_وتيلس_داتاسيت_ميكستور_إعداد": "trl.scripts.utils.DatasetMixtureConfig",
    "تعلم_معزز_سكريبتس_وتيلس_سكريبت_ارجومينتس": "trl.scripts.utils.ScriptArguments",
    "تعلم_معزز_سكريبتس_وتيلس_ينيت_زيرو_فيربوس": "trl.scripts.utils.init_zero_verbose",
    "تعلم_معزز_سكريبتس_ينف_برينت_ينف": "trl.scripts.env.print_env",
    "تعلم_معزز_كلي_اكسيليرات_إعداد_ريسولف_اكسيليرات_إعداد_ارجومينت": "trl.cli.accelerate_config.resolve_accelerate_config_argument",
    "تعلم_معزز_كلي_اكسيليرات_لاونتشير_لاونتش_ترينينج_سكريبت": "trl.cli.accelerate_launcher.launch_training_script",
    "تعلم_معزز_كلي_كوماندس_أساس_كوماند": "trl.cli.commands.base.Command",
    "تعلم_معزز_كلي_كوماندس_أساس_كوماند_ريجيستير": "trl.cli.commands.base.Command.register",
    "تعلم_معزز_كلي_كوماندس_أساس_كوماند_شغّل": "trl.cli.commands.base.Command.run",
    "تعلم_معزز_كلي_كوماندس_أساس_كوماند_كونتيكست": "trl.cli.commands.base.CommandContext",
    "تعلم_معزز_كلي_كوماندس_أساس_كوماند_كونتيكست_ارجف_بعد": "trl.cli.commands.base.CommandContext.argv_after",
    "تعلم_معزز_كلي_كوماندس_ترينينج_ترينينج_كوماند": "trl.cli.commands.training.TrainingCommand",
    "تعلم_معزز_كلي_كوماندس_ترينينج_ترينينج_كوماند_ريجيستير": "trl.cli.commands.training.TrainingCommand.register",
    "تعلم_معزز_كلي_كوماندس_ترينينج_ترينينج_كوماند_شغّل": "trl.cli.commands.training.TrainingCommand.run",
    "تعلم_معزز_كلي_كوماندس_جلب_كوماندس": "trl.cli.commands.get_commands",
    "تعلم_معزز_كلي_كوماندس_فلم_سيرف_فلم_سيرف_كوماند": "trl.cli.commands.vllm_serve.VllmServeCommand",
    "تعلم_معزز_كلي_كوماندس_فلم_سيرف_فلم_سيرف_كوماند_ريجيستير": "trl.cli.commands.vllm_serve.VllmServeCommand.register",
    "تعلم_معزز_كلي_كوماندس_فلم_سيرف_فلم_سيرف_كوماند_شغّل": "trl.cli.commands.vllm_serve.VllmServeCommand.run",
    "تعلم_معزز_كلي_كوماندس_ينف_ينف_كوماند": "trl.cli.commands.env.EnvCommand",
    "تعلم_معزز_كلي_كوماندس_ينف_ينف_كوماند_ريجيستير": "trl.cli.commands.env.EnvCommand.register",
    "تعلم_معزز_كلي_كوماندس_ينف_ينف_كوماند_شغّل": "trl.cli.commands.env.EnvCommand.run",
    "تعلم_معزز_كيرنيلس_مقطّع_لوجبروب_مقطّع_سجل_بروب_فونكتيون": "trl.kernels.chunked_logprob.ChunkedLogProbFunction",
    "تعلم_معزز_كيرنيلس_مقطّع_لوجبروب_مقطّع_سجل_بروب_فونكتيون_باكوارد": "trl.kernels.chunked_logprob.ChunkedLogProbFunction.backward",
    "تعلم_معزز_كيرنيلس_مقطّع_لوجبروب_مقطّع_سجل_بروب_فونكتيون_فوروارد": "trl.kernels.chunked_logprob.ChunkedLogProbFunction.forward",
    "تعلم_معزز_موديلس_اكتيفاتيون_وفلودينج_جلب_اكت_وفلودينج_كتكس_ماناجير": "trl.models.activation_offloading.get_act_offloading_ctx_manager",
    "تعلم_معزز_موديلس_اكتيفاتيون_وفلودينج_نو_وب_ماناجير": "trl.models.activation_offloading.NoOpManager",
    "تعلم_معزز_موديلس_اكتيفاتيون_وفلودينج_وفلود_اكتيفاتيونس": "trl.models.activation_offloading.OffloadActivations",
    "تعلم_معزز_موديلس_اكتيفاتيون_وفلودينج_وفلود_اكتيفاتيونس_حدّث_موديل_بارامس": "trl.models.activation_offloading.OffloadActivations.update_model_params",
    "تعلم_معزز_موديلس_سيليكتيف_اكتيفاتيون_تشيكبوينتينج_ينابل_سيليكتيف_اكتيفاتيون_تشيكبوينتينج": "trl.models.selective_activation_checkpointing.enable_selective_activation_checkpointing",
}

TRL_CONSTS = {
    "تعلم_معزز_ريواردس_اكوراسي_ريواردس_GRADE_مهلة": "trl.rewards.accuracy_rewards.GRADE_TIMEOUT",
    "تعلم_معزز_سكريبتس_وتيلس_TYPE_تشيكينج": "trl.scripts.utils.TYPE_CHECKING",
    "تعلم_معزز_كيرنيلس_مقطّع_لوجبروب_TOKEN_CHUNK_SIZE": "trl.kernels.chunked_logprob.TOKEN_CHUNK_SIZE",
}

IMPORT_MODULES = ['trl', 'trl.cli.accelerate_config', 'trl.cli.accelerate_launcher', 'trl.cli.commands', 'trl.cli.commands.base', 'trl.cli.commands.env', 'trl.cli.commands.training', 'trl.cli.commands.vllm_serve', 'trl.cli.main', 'trl.distributed', 'trl.generation.async_vllm_client', 'trl.generation.vllm_client', 'trl.generation.weight_transfer', 'trl.import_utils', 'trl.kernels.chunked_logprob', 'trl.models.activation_offloading', 'trl.models.selective_activation_checkpointing', 'trl.rewards.accuracy_rewards', 'trl.rewards.format_rewards', 'trl.rewards.other_rewards', 'trl.scripts.distillation', 'trl.scripts.dpo', 'trl.scripts.env', 'trl.scripts.grpo', 'trl.scripts.kto', 'trl.scripts.reward', 'trl.scripts.rloo', 'trl.scripts.sft', 'trl.scripts.utils', 'trl.scripts.vllm_serve', 'trl.trainer.model_config']
IMPORT_CHECK = r"(?<![\w.])(?:trl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRL_HELP = [
    "# trl - التعلم المعزز للنماذج اللغوية",
]

_TRL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _trl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRL_CONSTS:
        return TRL_CONSTS[word]
    if word in TRL_FUNCS:
        return TRL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRL_TOKEN.sub(_trl_replace, text)
