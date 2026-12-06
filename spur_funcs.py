"""مولّد تلقائياً — مكتبة spur لـ APL.

مكتبة spur للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spur، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPUR_FUNCS = {
    "سبور_تيمبدير_إنشاء_تيمبوراري_دير": "spur.tempdir.create_temporary_dir",
    "سبور_ريسولتس_شغّل_بروسيس_خطأ": "spur.results.RunProcessError",
    "سبور_ريسولتس_نتيجة": "spur.results.result",
    "سبور_ريسولتس_يكسيكوتيون_نتيجة": "spur.results.ExecutionResult",
    "سبور_ريسولتس_يكسيكوتيون_نتيجة_إلى_خطأ": "spur.results.ExecutionResult.to_error",
    "سبور_سش_اكسيبت_باراميكو_بوليسي": "spur.ssh.AcceptParamikoPolicy",
    "سبور_سش_اكسيبت_باراميكو_بوليسي_ميسينج_هوست_مفتاح": "spur.ssh.AcceptParamikoPolicy.missing_host_key",
    "سبور_سش_سش_بروسيس": "spur.ssh.SshProcess",
    "سبور_سش_سش_بروسيس_انتظار_فور_نتيجة": "spur.ssh.SshProcess.wait_for_result",
    "سبور_سش_سش_بروسيس_ستدين_اكتب": "spur.ssh.SshProcess.stdin_write",
    "سبور_سش_سش_بروسيس_سيند_سيجنال": "spur.ssh.SshProcess.send_signal",
    "سبور_سش_سش_بروسيس_هل_رونينج": "spur.ssh.SshProcess.is_running",
    "سبور_سش_سش_شيل": "spur.ssh.SshShell",
    "سبور_سش_سش_شيل_أغلق": "spur.ssh.SshShell.close",
    "سبور_سش_سش_شيل_افتح": "spur.ssh.SshShell.open",
    "سبور_سش_سش_شيل_تيمبوراري_دير": "spur.ssh.SshShell.temporary_dir",
    "سبور_سش_سش_شيل_سباون": "spur.ssh.SshShell.spawn",
    "سبور_سش_سش_شيل_شغّل": "spur.ssh.SshShell.run",
    "سبور_سش_سش_شيل_وبلود_دير": "spur.ssh.SshShell.upload_dir",
    "سبور_سش_سفتب_ملف": "spur.ssh.SftpFile",
    "سبور_سش_سفتب_ملف_أغلق": "spur.ssh.SftpFile.close",
    "سبور_سش_سفتب_ملف_ريدابل": "spur.ssh.SftpFile.readable",
    "سبور_سش_سفتب_ملف_سيكابل": "spur.ssh.SftpFile.seekable",
    "سبور_سش_سفتب_ملف_وريتابل": "spur.ssh.SftpFile.writable",
    "سبور_سش_ش_شيل_نوع": "spur.ssh.ShShellType",
    "سبور_سش_ش_شيل_نوع_جينيرات_شغّل_كوماند": "spur.ssh.ShShellType.generate_run_command",
    "سبور_سش_شيل_أنواع": "spur.ssh.ShellTypes",
    "سبور_سش_كونيكتيون_خطأ": "spur.ssh.ConnectionError",
    "سبور_سش_ميسينج_هوست_مفتاح": "spur.ssh.MissingHostKey",
    "سبور_سش_مينيمال_شيل_نوع": "spur.ssh.MinimalShellType",
    "سبور_سش_مينيمال_شيل_نوع_جينيرات_شغّل_كوماند": "spur.ssh.MinimalShellType.generate_run_command",
    "سبور_سش_ونسوبورتيد_ارجومينت_خطأ": "spur.ssh.UnsupportedArgumentError",
    "سبور_سش_يسكاب_ش": "spur.ssh.escape_sh",
    "سبور_فيليس_ملف_وبيراتيونس": "spur.files.FileOperations",
    "سبور_فيليس_ملف_وبيراتيونس_اكتب_ملف": "spur.files.FileOperations.write_file",
    "سبور_فيليس_ملف_وبيراتيونس_انسخ_ملف": "spur.files.FileOperations.copy_file",
    "سبور_لوكال_لوكال_بروسيس": "spur.local.LocalProcess",
    "سبور_لوكال_لوكال_بروسيس_انتظار_فور_نتيجة": "spur.local.LocalProcess.wait_for_result",
    "سبور_لوكال_لوكال_بروسيس_ستدين_اكتب": "spur.local.LocalProcess.stdin_write",
    "سبور_لوكال_لوكال_بروسيس_سيند_سيجنال": "spur.local.LocalProcess.send_signal",
    "سبور_لوكال_لوكال_بروسيس_هل_رونينج": "spur.local.LocalProcess.is_running",
    "سبور_لوكال_لوكال_شيل": "spur.local.LocalShell",
    "سبور_لوكال_لوكال_شيل_أغلق": "spur.local.LocalShell.close",
    "سبور_لوكال_لوكال_شيل_افتح": "spur.local.LocalShell.open",
    "سبور_لوكال_لوكال_شيل_اكتب_ملف": "spur.local.LocalShell.write_file",
    "سبور_لوكال_لوكال_شيل_تيمبوراري_دير": "spur.local.LocalShell.temporary_dir",
    "سبور_لوكال_لوكال_شيل_سباون": "spur.local.LocalShell.spawn",
    "سبور_لوكال_لوكال_شيل_شغّل": "spur.local.LocalShell.run",
    "سبور_لوكال_لوكال_شيل_وبلود_دير": "spur.local.LocalShell.upload_dir",
    "سبور_لوكال_لوكال_شيل_وبلود_ملف": "spur.local.LocalShell.upload_file",
    "سبور_يرورس_كاولد_نوت_تشانج_ديريكتوري_خطأ": "spur.errors.CouldNotChangeDirectoryError",
    "سبور_يرورس_كوماند_ينيتياليزاتيون_خطأ": "spur.errors.CommandInitializationError",
    "سبور_يرورس_نو_سوتش_كوماند_خطأ": "spur.errors.NoSuchCommandError",
    "سبور_يو_تشانيل": "spur.io.Channel",
    "سبور_يو_يو_هاندلير": "spur.io.IoHandler",
    "سبور_يو_يو_هاندلير_انتظار": "spur.io.IoHandler.wait",
}

SPUR_CONSTS = {
}

IMPORT_MODULES = ['spur', 'spur.errors', 'spur.files', 'spur.io', 'spur.local', 'spur.results', 'spur.ssh', 'spur.tempdir']
IMPORT_CHECK = r"(?<![\w.])(?:spur)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPUR_HELP = [
    "# spur - مكتبة spur للغة APL",
]

_SPUR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spur_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPUR_CONSTS:
        return SPUR_CONSTS[word]
    if word in SPUR_FUNCS:
        return SPUR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPUR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPUR_TOKEN.sub(_spur_replace, text)
