Last updated: 2026-12-02

# مكتبة trl للغة APL

التعلم المعزز للنماذج اللغوية. كلمات عربية للغة APL تلف حزمة Python الحقيقية `trl`.

## التثبيت

```
عمار مكتبة تحميل trl
```

أو من داخل مشروعك:

```apl
استورد trl
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `trl`، فلازم تكون متسطبة:

```
pip install trl
```

## الكلمات اللي بتضيفها

**107 عنصراً عربياً** (الدوال: 104، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تعلم_معزز_ترينير_موديل_إعداد_موديل_إعداد` | `trl.trainer.model_config.ModelConfig` | دالة |
| `تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت` | `trl.generation.async_vllm_client.AsyncVLLMClient` | دالة |
| `تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_انتظار_فور_سيرفير_ريدي` | `trl.generation.async_vllm_client.AsyncVLLMClient.wait_for_server_ready` | دالة |
| `تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_باوس` | `trl.generation.async_vllm_client.AsyncVLLMClient.pause` | دالة |
| `تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_بدء_ويغت_حدّث` | `trl.generation.async_vllm_client.AsyncVLLMClient.start_weight_update` | دالة |
| `تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_جلب_أقصى_موديل_طول` | `trl.generation.async_vllm_client.AsyncVLLMClient.get_max_model_len` | دالة |
| `تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_جلب_دتيب` | `trl.generation.async_vllm_client.AsyncVLLMClient.get_dtype` | دالة |
| `تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_جلب_سيرفير_معلومات` | `trl.generation.async_vllm_client.AsyncVLLMClient.get_server_info` | دالة |
| `تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_جلب_ورلد_حجم` | `trl.generation.async_vllm_client.AsyncVLLMClient.get_world_size` | دالة |
| `تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_حدّث_ويغتس` | `trl.generation.async_vllm_client.AsyncVLLMClient.update_weights` | دالة |
| `تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_حمّل_لورا_ادابتير` | `trl.generation.async_vllm_client.AsyncVLLMClient.load_lora_adapter` | دالة |
| `تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_ريسوم` | `trl.generation.async_vllm_client.AsyncVLLMClient.resume` | دالة |
| `تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_فينيش_ويغت_حدّث` | `trl.generation.async_vllm_client.AsyncVLLMClient.finish_weight_update` | دالة |
| `تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_ونلود_لورا_ادابتير` | `trl.generation.async_vllm_client.AsyncVLLMClient.unload_lora_adapter` | دالة |
| `تعلم_معزز_جينيراتيون_اسينك_فلم_كلينت_اسينك_VLLM_كلينت_ينيت_ويغت_ترانسفير_ينجين` | `trl.generation.async_vllm_client.AsyncVLLMClient.init_weight_transfer_engine` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت` | `trl.generation.vllm_client.VLLMClient` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_أغلق_كومونيكاتور` | `trl.generation.vllm_client.VLLMClient.close_communicator` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_تشات` | `trl.generation.vllm_client.VLLMClient.chat` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_تشيك_سيرفير` | `trl.generation.vllm_client.VLLMClient.check_server` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_جلب_تسلسل_لوجبروبس` | `trl.generation.vllm_client.VLLMClient.get_sequence_logprobs` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_جلب_سيرفير_معلومات` | `trl.generation.vllm_client.VLLMClient.get_server_info` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_جلب_ورلد_حجم` | `trl.generation.vllm_client.VLLMClient.get_world_size` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_جينيرات` | `trl.generation.vllm_client.VLLMClient.generate` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_حدّث_موديل_بارامس` | `trl.generation.vllm_client.VLLMClient.update_model_params` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_حدّث_ناميد_بارام` | `trl.generation.vllm_client.VLLMClient.update_named_param` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_حدّث_ناميد_بارامس` | `trl.generation.vllm_client.VLLMClient.update_named_params` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_ريسيت_بريفيكس_ذاكرة_مؤقتة` | `trl.generation.vllm_client.VLLMClient.reset_prefix_cache` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_ويغت_حدّث` | `trl.generation.vllm_client.VLLMClient.weight_update` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_يماج_فيتوريس` | `trl.generation.vllm_client.VLLMClient.image_features` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_VLLM_كلينت_ينيت_كومونيكاتور` | `trl.generation.vllm_client.VLLMClient.init_communicator` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_إلى_وبيني_ميساجيس` | `trl.generation.vllm_client.to_openai_messages` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_بارس_جينيرات_لوجبروبس` | `trl.generation.vllm_client.parse_generate_logprobs` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_بارس_لوجبروبس` | `trl.generation.vllm_client.parse_logprobs` | دالة |
| `تعلم_معزز_جينيراتيون_فلم_كلينت_بيل_إلى_أساس_64` | `trl.generation.vllm_client.pil_to_base64` | دالة |
| `تعلم_معزز_جينيراتيون_ويغت_ترانسفير_ويغت_ترانسفير_كلينت` | `trl.generation.weight_transfer.WeightTransferClient` | دالة |
| `تعلم_معزز_جينيراتيون_ويغت_ترانسفير_ويغت_ترانسفير_كلينت_باوس` | `trl.generation.weight_transfer.WeightTransferClient.pause` | دالة |
| `تعلم_معزز_جينيراتيون_ويغت_ترانسفير_ويغت_ترانسفير_كلينت_ديستروي` | `trl.generation.weight_transfer.WeightTransferClient.destroy` | دالة |
| `تعلم_معزز_جينيراتيون_ويغت_ترانسفير_ويغت_ترانسفير_كلينت_ريسوم` | `trl.generation.weight_transfer.WeightTransferClient.resume` | دالة |
| `تعلم_معزز_جينيراتيون_ويغت_ترانسفير_ويغت_ترانسفير_كلينت_سيند_ويغتس` | `trl.generation.weight_transfer.WeightTransferClient.send_weights` | دالة |
| `تعلم_معزز_جينيراتيون_ويغت_ترانسفير_ويغت_ترانسفير_كلينت_ينيت_ويغت_ترانسفير` | `trl.generation.weight_transfer.WeightTransferClient.init_weight_transfer` | دالة |
| `تعلم_معزز_ديستريبوتيد_ديستريبوتيد_باكيند` | `trl.distributed.DistributedBackend` | دالة |
| `تعلم_معزز_ديستريبوتيد_ديستريبوتيد_باكيند_جاثير_بارامس` | `trl.distributed.DistributedBackend.gather_params` | دالة |
| `تعلم_معزز_ديستريبوتيد_ديستريبوتيد_باكيند_سومون_فول_بارامس` | `trl.distributed.DistributedBackend.summon_full_params` | دالة |
| `تعلم_معزز_ريواردس_اكوراسي_ريواردس_اكوراسي_ريوارد` | `trl.rewards.accuracy_rewards.accuracy_reward` | دالة |
| `تعلم_معزز_ريواردس_اكوراسي_ريواردس_جلب_كوسين_سكاليد_ريوارد` | `trl.rewards.accuracy_rewards.get_cosine_scaled_reward` | دالة |
| `تعلم_معزز_ريواردس_اكوراسي_ريواردس_ريسونينج_اكوراسي_ريوارد` | `trl.rewards.accuracy_rewards.reasoning_accuracy_reward` | دالة |
| `تعلم_معزز_ريواردس_فورمات_ريواردس_ثينك_فورمات_ريوارد` | `trl.rewards.format_rewards.think_format_reward` | دالة |
| `تعلم_معزز_ريواردس_وثير_ريواردس_جلب_ريبيتيتيون_بينالتي_ريوارد` | `trl.rewards.other_rewards.get_repetition_penalty_reward` | دالة |
| `تعلم_معزز_ريواردس_وثير_ريواردس_جلب_سوفت_وفيرلونج_بونيشمينت` | `trl.rewards.other_rewards.get_soft_overlong_punishment` | دالة |
| `تعلم_معزز_سكريبتس_جربو_GRPO_سكريبت_ارجومينتس` | `trl.scripts.grpo.GRPOScriptArguments` | دالة |
| `تعلم_معزز_سكريبتس_جربو_ماك_بارسير` | `trl.scripts.grpo.make_parser` | دالة |
| `تعلم_معزز_سكريبتس_جربو_مين` | `trl.scripts.grpo.main` | دالة |
| `تعلم_معزز_سكريبتس_دبو_ماك_بارسير` | `trl.scripts.dpo.make_parser` | دالة |
| `تعلم_معزز_سكريبتس_دبو_مين` | `trl.scripts.dpo.main` | دالة |
| `تعلم_معزز_سكريبتس_ديستيلاتيون_ماك_بارسير` | `trl.scripts.distillation.make_parser` | دالة |
| `تعلم_معزز_سكريبتس_ديستيلاتيون_مين` | `trl.scripts.distillation.main` | دالة |
| `تعلم_معزز_سكريبتس_رلو_RLOO_سكريبت_ارجومينتس` | `trl.scripts.rloo.RLOOScriptArguments` | دالة |
| `تعلم_معزز_سكريبتس_رلو_ماك_بارسير` | `trl.scripts.rloo.make_parser` | دالة |
| `تعلم_معزز_سكريبتس_رلو_مين` | `trl.scripts.rloo.main` | دالة |
| `تعلم_معزز_سكريبتس_ريوارد_ماك_بارسير` | `trl.scripts.reward.make_parser` | دالة |
| `تعلم_معزز_سكريبتس_ريوارد_مين` | `trl.scripts.reward.main` | دالة |
| `تعلم_معزز_سكريبتس_سفت_ماك_بارسير` | `trl.scripts.sft.make_parser` | دالة |
| `تعلم_معزز_سكريبتس_سفت_مين` | `trl.scripts.sft.main` | دالة |
| `تعلم_معزز_سكريبتس_فلم_سيرف_بويلد_كوماند` | `trl.scripts.vllm_serve.build_command` | دالة |
| `تعلم_معزز_سكريبتس_فلم_سيرف_سكريبت_ارجومينتس` | `trl.scripts.vllm_serve.ScriptArguments` | دالة |
| `تعلم_معزز_سكريبتس_فلم_سيرف_ماك_بارسير` | `trl.scripts.vllm_serve.make_parser` | دالة |
| `تعلم_معزز_سكريبتس_فلم_سيرف_مين` | `trl.scripts.vllm_serve.main` | دالة |
| `تعلم_معزز_سكريبتس_كتو_ماك_بارسير` | `trl.scripts.kto.make_parser` | دالة |
| `تعلم_معزز_سكريبتس_كتو_مين` | `trl.scripts.kto.main` | دالة |
| `تعلم_معزز_سكريبتس_وتيلس_ترل_بارسير` | `trl.scripts.utils.TrlParser` | دالة |
| `تعلم_معزز_سكريبتس_وتيلس_ترل_بارسير_بارس_ارجس_اند_إعداد` | `trl.scripts.utils.TrlParser.parse_args_and_config` | دالة |
| `تعلم_معزز_سكريبتس_وتيلس_ترل_بارسير_ضبط_ديفاولتس_ويث_إعداد` | `trl.scripts.utils.TrlParser.set_defaults_with_config` | دالة |
| `تعلم_معزز_سكريبتس_وتيلس_جلب_جيت_كوميت_هاش` | `trl.scripts.utils.get_git_commit_hash` | دالة |
| `تعلم_معزز_سكريبتس_وتيلس_جلب_داتاسيت` | `trl.scripts.utils.get_dataset` | دالة |
| `تعلم_معزز_سكريبتس_وتيلس_داتاسيت_إعداد` | `trl.scripts.utils.DatasetConfig` | دالة |
| `تعلم_معزز_سكريبتس_وتيلس_داتاسيت_ميكستور_إعداد` | `trl.scripts.utils.DatasetMixtureConfig` | دالة |
| `تعلم_معزز_سكريبتس_وتيلس_سكريبت_ارجومينتس` | `trl.scripts.utils.ScriptArguments` | دالة |
| `تعلم_معزز_سكريبتس_وتيلس_ينيت_زيرو_فيربوس` | `trl.scripts.utils.init_zero_verbose` | دالة |
| `تعلم_معزز_سكريبتس_ينف_برينت_ينف` | `trl.scripts.env.print_env` | دالة |
| `تعلم_معزز_كلي_اكسيليرات_إعداد_ريسولف_اكسيليرات_إعداد_ارجومينت` | `trl.cli.accelerate_config.resolve_accelerate_config_argument` | دالة |
| `تعلم_معزز_كلي_اكسيليرات_لاونتشير_لاونتش_ترينينج_سكريبت` | `trl.cli.accelerate_launcher.launch_training_script` | دالة |
| `تعلم_معزز_كلي_كوماندس_أساس_كوماند` | `trl.cli.commands.base.Command` | دالة |
| `تعلم_معزز_كلي_كوماندس_أساس_كوماند_ريجيستير` | `trl.cli.commands.base.Command.register` | دالة |
| `تعلم_معزز_كلي_كوماندس_أساس_كوماند_شغّل` | `trl.cli.commands.base.Command.run` | دالة |
| `تعلم_معزز_كلي_كوماندس_أساس_كوماند_كونتيكست` | `trl.cli.commands.base.CommandContext` | دالة |
| `تعلم_معزز_كلي_كوماندس_أساس_كوماند_كونتيكست_ارجف_بعد` | `trl.cli.commands.base.CommandContext.argv_after` | دالة |
| `تعلم_معزز_كلي_كوماندس_ترينينج_ترينينج_كوماند` | `trl.cli.commands.training.TrainingCommand` | دالة |
| `تعلم_معزز_كلي_كوماندس_ترينينج_ترينينج_كوماند_ريجيستير` | `trl.cli.commands.training.TrainingCommand.register` | دالة |
| `تعلم_معزز_كلي_كوماندس_ترينينج_ترينينج_كوماند_شغّل` | `trl.cli.commands.training.TrainingCommand.run` | دالة |
| `تعلم_معزز_كلي_كوماندس_جلب_كوماندس` | `trl.cli.commands.get_commands` | دالة |
| `تعلم_معزز_كلي_كوماندس_فلم_سيرف_فلم_سيرف_كوماند` | `trl.cli.commands.vllm_serve.VllmServeCommand` | دالة |
| `تعلم_معزز_كلي_كوماندس_فلم_سيرف_فلم_سيرف_كوماند_ريجيستير` | `trl.cli.commands.vllm_serve.VllmServeCommand.register` | دالة |
| `تعلم_معزز_كلي_كوماندس_فلم_سيرف_فلم_سيرف_كوماند_شغّل` | `trl.cli.commands.vllm_serve.VllmServeCommand.run` | دالة |
| `تعلم_معزز_كلي_كوماندس_ينف_ينف_كوماند` | `trl.cli.commands.env.EnvCommand` | دالة |
| `تعلم_معزز_كلي_كوماندس_ينف_ينف_كوماند_ريجيستير` | `trl.cli.commands.env.EnvCommand.register` | دالة |
| `تعلم_معزز_كلي_كوماندس_ينف_ينف_كوماند_شغّل` | `trl.cli.commands.env.EnvCommand.run` | دالة |
| `تعلم_معزز_كيرنيلس_مقطّع_لوجبروب_مقطّع_سجل_بروب_فونكتيون` | `trl.kernels.chunked_logprob.ChunkedLogProbFunction` | دالة |
| `تعلم_معزز_كيرنيلس_مقطّع_لوجبروب_مقطّع_سجل_بروب_فونكتيون_باكوارد` | `trl.kernels.chunked_logprob.ChunkedLogProbFunction.backward` | دالة |
| `تعلم_معزز_كيرنيلس_مقطّع_لوجبروب_مقطّع_سجل_بروب_فونكتيون_فوروارد` | `trl.kernels.chunked_logprob.ChunkedLogProbFunction.forward` | دالة |
| `تعلم_معزز_موديلس_اكتيفاتيون_وفلودينج_جلب_اكت_وفلودينج_كتكس_ماناجير` | `trl.models.activation_offloading.get_act_offloading_ctx_manager` | دالة |
| `تعلم_معزز_موديلس_اكتيفاتيون_وفلودينج_نو_وب_ماناجير` | `trl.models.activation_offloading.NoOpManager` | دالة |
| `تعلم_معزز_موديلس_اكتيفاتيون_وفلودينج_وفلود_اكتيفاتيونس` | `trl.models.activation_offloading.OffloadActivations` | دالة |
| `تعلم_معزز_موديلس_اكتيفاتيون_وفلودينج_وفلود_اكتيفاتيونس_حدّث_موديل_بارامس` | `trl.models.activation_offloading.OffloadActivations.update_model_params` | دالة |
| `تعلم_معزز_موديلس_سيليكتيف_اكتيفاتيون_تشيكبوينتينج_ينابل_سيليكتيف_اكتيفاتيون_تشيكبوينتينج` | `trl.models.selective_activation_checkpointing.enable_selective_activation_checkpointing` | دالة |
| `تعلم_معزز_ريواردس_اكوراسي_ريواردس_GRADE_مهلة` | `trl.rewards.accuracy_rewards.GRADE_TIMEOUT` | ثابت |
| `تعلم_معزز_سكريبتس_وتيلس_TYPE_تشيكينج` | `trl.scripts.utils.TYPE_CHECKING` | ثابت |
| `تعلم_معزز_كيرنيلس_مقطّع_لوجبروب_TOKEN_CHUNK_SIZE` | `trl.kernels.chunked_logprob.TOKEN_CHUNK_SIZE` | ثابت |
