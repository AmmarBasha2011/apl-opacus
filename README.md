Last updated: 2026-12-08

# مكتبة opacus للغة APL

مكتبة benchmarks للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `benchmarks`.

## التثبيت

```
عمار مكتبة تحميل opacus
```

أو من داخل مشروعك:

```apl
استورد benchmarks
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `benchmarks`، فلازم تكون متسطبة:

```
pip install opacus
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 30، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بينتشماركس_بينتشمارك_لير_شغّل_لير_بينتشمارك` | `benchmarks.benchmark_layer.run_layer_benchmark` | دالة |
| `بينتشماركس_بينتشمارك_لير_مين` | `benchmarks.benchmark_layer.main` | دالة |
| `بينتشماركس_شغّل_بينتشماركس_شغّل_اند_ساف_بينتشمارك` | `benchmarks.run_benchmarks.run_and_save_benchmark` | دالة |
| `بينتشماركس_شغّل_بينتشماركس_مين` | `benchmarks.run_benchmarks.main` | دالة |
| `بينتشماركس_ليرس_LSTM_أساس` | `benchmarks.layers.LSTMBase` | دالة |
| `بينتشماركس_ليرس_LSTM_أساس_فوروارد_فقط` | `benchmarks.layers.LSTMBase.forward_only` | دالة |
| `بينتشماركس_ليرس_MHA_أساس` | `benchmarks.layers.MHABase` | دالة |
| `بينتشماركس_ليرس_MHA_أساس_فوروارد_فقط` | `benchmarks.layers.MHABase.forward_only` | دالة |
| `بينتشماركس_ليرس_RNN_أساس` | `benchmarks.layers.RNNBase` | دالة |
| `بينتشماركس_ليرس_RNN_أساس_فوروارد_فقط` | `benchmarks.layers.RNNBase.forward_only` | دالة |
| `بينتشماركس_ليرس_جمّع_نورم_أساس` | `benchmarks.layers.GroupNormBase` | دالة |
| `بينتشماركس_ليرس_كونف_أساس` | `benchmarks.layers.ConvBase` | دالة |
| `بينتشماركس_ليرس_لير` | `benchmarks.layers.Layer` | دالة |
| `بينتشماركس_ليرس_لير_إلى` | `benchmarks.layers.Layer.to` | دالة |
| `بينتشماركس_ليرس_لير_فاكتوري` | `benchmarks.layers.LayerFactory` | دالة |
| `بينتشماركس_ليرس_لير_فاكتوري_إنشاء` | `benchmarks.layers.LayerFactory.create` | دالة |
| `بينتشماركس_ليرس_لير_فوروارد_باكوارد` | `benchmarks.layers.Layer.forward_backward` | دالة |
| `بينتشماركس_ليرس_لير_فوروارد_فقط` | `benchmarks.layers.Layer.forward_only` | دالة |
| `بينتشماركس_ليرس_لير_ماك_بريفات` | `benchmarks.layers.Layer.make_private` | دالة |
| `بينتشماركس_ليرس_لير_نورم_أساس` | `benchmarks.layers.LayerNormBase` | دالة |
| `بينتشماركس_ليرس_لير_نوع` | `benchmarks.layers.LayerType` | دالة |
| `بينتشماركس_ليرس_لينير_أساس` | `benchmarks.layers.LinearBase` | دالة |
| `بينتشماركس_ليرس_يمبيدينج_أساس` | `benchmarks.layers.EmbeddingBase` | دالة |
| `بينتشماركس_ليرس_ينستانك_نورم_أساس` | `benchmarks.layers.InstanceNormBase` | دالة |
| `بينتشماركس_وتيلس_جلب_لير_ضبط` | `benchmarks.utils.get_layer_set` | دالة |
| `بينتشماركس_وتيلس_جلب_مسار` | `benchmarks.utils.get_path` | دالة |
| `بينتشماركس_وتيلس_جينيرات_ريبورت` | `benchmarks.utils.generate_report` | دالة |
| `بينتشماركس_وتيلس_ريسيت_بيك_ميموري_إحصاءات` | `benchmarks.utils.reset_peak_memory_stats` | دالة |
| `بينتشماركس_وتيلس_ساف_ريسولتس` | `benchmarks.utils.save_results` | دالة |
| `بينتشماركس_وتيلس_ميموري` | `benchmarks.utils.Memory` | دالة |
| `بينتشماركس_ليرس_لير_نوع_CONV` | `benchmarks.layers.LayerType.CONV` | ثابت |
| `بينتشماركس_ليرس_لير_نوع_DPGRU` | `benchmarks.layers.LayerType.DPGRU` | ثابت |
| `بينتشماركس_ليرس_لير_نوع_DPMHA` | `benchmarks.layers.LayerType.DPMHA` | ثابت |
| `بينتشماركس_ليرس_لير_نوع_DPRNN` | `benchmarks.layers.LayerType.DPRNN` | ثابت |
| `بينتشماركس_ليرس_لير_نوع_GRU` | `benchmarks.layers.LayerType.GRU` | ثابت |
| `بينتشماركس_ليرس_لير_نوع_LSTM` | `benchmarks.layers.LayerType.LSTM` | ثابت |
| `بينتشماركس_ليرس_لير_نوع_MHA` | `benchmarks.layers.LayerType.MHA` | ثابت |
| `بينتشماركس_ليرس_لير_نوع_RNN` | `benchmarks.layers.LayerType.RNN` | ثابت |
| `بينتشماركس_ليرس_لير_نوع_جراوبنورم` | `benchmarks.layers.LayerType.GROUPNORM` | ثابت |
| `بينتشماركس_ليرس_لير_نوع_دبلستم` | `benchmarks.layers.LayerType.DPLSTM` | ثابت |
| `بينتشماركس_ليرس_لير_نوع_ليرنورم` | `benchmarks.layers.LayerType.LAYERNORM` | ثابت |
| `بينتشماركس_ليرس_لير_نوع_لينير` | `benchmarks.layers.LayerType.LINEAR` | ثابت |
| `بينتشماركس_ليرس_لير_نوع_يمبيدينج` | `benchmarks.layers.LayerType.EMBEDDING` | ثابت |
| `بينتشماركس_ليرس_لير_نوع_ينستانسينورم` | `benchmarks.layers.LayerType.INSTANCENORM` | ثابت |
