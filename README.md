# مكتبة spur للغة APL

مكتبة spur للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `spur`.

## التثبيت

```
عمار مكتبة تحميل spur
```

أو من داخل مشروعك:

```apl
استورد spur
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `spur`، فلازم تكون متسطبة:

```
pip install spur
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 56، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبور_تيمبدير_إنشاء_تيمبوراري_دير` | `spur.tempdir.create_temporary_dir` | دالة |
| `سبور_ريسولتس_شغّل_بروسيس_خطأ` | `spur.results.RunProcessError` | دالة |
| `سبور_ريسولتس_نتيجة` | `spur.results.result` | دالة |
| `سبور_ريسولتس_يكسيكوتيون_نتيجة` | `spur.results.ExecutionResult` | دالة |
| `سبور_ريسولتس_يكسيكوتيون_نتيجة_إلى_خطأ` | `spur.results.ExecutionResult.to_error` | دالة |
| `سبور_سش_اكسيبت_باراميكو_بوليسي` | `spur.ssh.AcceptParamikoPolicy` | دالة |
| `سبور_سش_اكسيبت_باراميكو_بوليسي_ميسينج_هوست_مفتاح` | `spur.ssh.AcceptParamikoPolicy.missing_host_key` | دالة |
| `سبور_سش_سش_بروسيس` | `spur.ssh.SshProcess` | دالة |
| `سبور_سش_سش_بروسيس_انتظار_فور_نتيجة` | `spur.ssh.SshProcess.wait_for_result` | دالة |
| `سبور_سش_سش_بروسيس_ستدين_اكتب` | `spur.ssh.SshProcess.stdin_write` | دالة |
| `سبور_سش_سش_بروسيس_سيند_سيجنال` | `spur.ssh.SshProcess.send_signal` | دالة |
| `سبور_سش_سش_بروسيس_هل_رونينج` | `spur.ssh.SshProcess.is_running` | دالة |
| `سبور_سش_سش_شيل` | `spur.ssh.SshShell` | دالة |
| `سبور_سش_سش_شيل_أغلق` | `spur.ssh.SshShell.close` | دالة |
| `سبور_سش_سش_شيل_افتح` | `spur.ssh.SshShell.open` | دالة |
| `سبور_سش_سش_شيل_تيمبوراري_دير` | `spur.ssh.SshShell.temporary_dir` | دالة |
| `سبور_سش_سش_شيل_سباون` | `spur.ssh.SshShell.spawn` | دالة |
| `سبور_سش_سش_شيل_شغّل` | `spur.ssh.SshShell.run` | دالة |
| `سبور_سش_سش_شيل_وبلود_دير` | `spur.ssh.SshShell.upload_dir` | دالة |
| `سبور_سش_سفتب_ملف` | `spur.ssh.SftpFile` | دالة |
| `سبور_سش_سفتب_ملف_أغلق` | `spur.ssh.SftpFile.close` | دالة |
| `سبور_سش_سفتب_ملف_ريدابل` | `spur.ssh.SftpFile.readable` | دالة |
| `سبور_سش_سفتب_ملف_سيكابل` | `spur.ssh.SftpFile.seekable` | دالة |
| `سبور_سش_سفتب_ملف_وريتابل` | `spur.ssh.SftpFile.writable` | دالة |
| `سبور_سش_ش_شيل_نوع` | `spur.ssh.ShShellType` | دالة |
| `سبور_سش_ش_شيل_نوع_جينيرات_شغّل_كوماند` | `spur.ssh.ShShellType.generate_run_command` | دالة |
| `سبور_سش_شيل_أنواع` | `spur.ssh.ShellTypes` | دالة |
| `سبور_سش_كونيكتيون_خطأ` | `spur.ssh.ConnectionError` | دالة |
| `سبور_سش_ميسينج_هوست_مفتاح` | `spur.ssh.MissingHostKey` | دالة |
| `سبور_سش_مينيمال_شيل_نوع` | `spur.ssh.MinimalShellType` | دالة |
| `سبور_سش_مينيمال_شيل_نوع_جينيرات_شغّل_كوماند` | `spur.ssh.MinimalShellType.generate_run_command` | دالة |
| `سبور_سش_ونسوبورتيد_ارجومينت_خطأ` | `spur.ssh.UnsupportedArgumentError` | دالة |
| `سبور_سش_يسكاب_ش` | `spur.ssh.escape_sh` | دالة |
| `سبور_فيليس_ملف_وبيراتيونس` | `spur.files.FileOperations` | دالة |
| `سبور_فيليس_ملف_وبيراتيونس_اكتب_ملف` | `spur.files.FileOperations.write_file` | دالة |
| `سبور_فيليس_ملف_وبيراتيونس_انسخ_ملف` | `spur.files.FileOperations.copy_file` | دالة |
| `سبور_لوكال_لوكال_بروسيس` | `spur.local.LocalProcess` | دالة |
| `سبور_لوكال_لوكال_بروسيس_انتظار_فور_نتيجة` | `spur.local.LocalProcess.wait_for_result` | دالة |
| `سبور_لوكال_لوكال_بروسيس_ستدين_اكتب` | `spur.local.LocalProcess.stdin_write` | دالة |
| `سبور_لوكال_لوكال_بروسيس_سيند_سيجنال` | `spur.local.LocalProcess.send_signal` | دالة |
| `سبور_لوكال_لوكال_بروسيس_هل_رونينج` | `spur.local.LocalProcess.is_running` | دالة |
| `سبور_لوكال_لوكال_شيل` | `spur.local.LocalShell` | دالة |
| `سبور_لوكال_لوكال_شيل_أغلق` | `spur.local.LocalShell.close` | دالة |
| `سبور_لوكال_لوكال_شيل_افتح` | `spur.local.LocalShell.open` | دالة |
| `سبور_لوكال_لوكال_شيل_اكتب_ملف` | `spur.local.LocalShell.write_file` | دالة |
| `سبور_لوكال_لوكال_شيل_تيمبوراري_دير` | `spur.local.LocalShell.temporary_dir` | دالة |
| `سبور_لوكال_لوكال_شيل_سباون` | `spur.local.LocalShell.spawn` | دالة |
| `سبور_لوكال_لوكال_شيل_شغّل` | `spur.local.LocalShell.run` | دالة |
| `سبور_لوكال_لوكال_شيل_وبلود_دير` | `spur.local.LocalShell.upload_dir` | دالة |
| `سبور_لوكال_لوكال_شيل_وبلود_ملف` | `spur.local.LocalShell.upload_file` | دالة |
| `سبور_يرورس_كاولد_نوت_تشانج_ديريكتوري_خطأ` | `spur.errors.CouldNotChangeDirectoryError` | دالة |
| `سبور_يرورس_كوماند_ينيتياليزاتيون_خطأ` | `spur.errors.CommandInitializationError` | دالة |
| `سبور_يرورس_نو_سوتش_كوماند_خطأ` | `spur.errors.NoSuchCommandError` | دالة |
| `سبور_يو_تشانيل` | `spur.io.Channel` | دالة |
| `سبور_يو_يو_هاندلير` | `spur.io.IoHandler` | دالة |
| `سبور_يو_يو_هاندلير_انتظار` | `spur.io.IoHandler.wait` | دالة |
