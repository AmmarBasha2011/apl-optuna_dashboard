"""مولّد تلقائياً — مكتبة optuna_dashboard لـ APL.

مكتبة optuna_dashboard للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية optuna_dashboard، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPTUNA_DASHBOARD_FUNCS = {
    "وبتونا_داشبورد_اب_إنشاء_اب": "optuna_dashboard.app.create_app",
    "وبتونا_داشبورد_ارتيفاكت_باكوف_باكوف": "optuna_dashboard.artifact.backoff.Backoff",
    "وبتونا_داشبورد_ارتيفاكت_باكوف_باكوف_احذف": "optuna_dashboard.artifact.backoff.Backoff.remove",
    "وبتونا_داشبورد_ارتيفاكت_باكوف_باكوف_افتح": "optuna_dashboard.artifact.backoff.Backoff.open",
    "وبتونا_داشبورد_ارتيفاكت_باكوف_باكوف_اكتب": "optuna_dashboard.artifact.backoff.Backoff.write",
    "وبتونا_داشبورد_ارتيفاكت_بروتوكول_ارتيفاكت_باكيند": "optuna_dashboard.artifact.protocol.ArtifactBackend",
    "وبتونا_داشبورد_ارتيفاكت_بروتوكول_ارتيفاكت_باكيند_احذف": "optuna_dashboard.artifact.protocol.ArtifactBackend.remove",
    "وبتونا_داشبورد_ارتيفاكت_بروتوكول_ارتيفاكت_باكيند_افتح": "optuna_dashboard.artifact.protocol.ArtifactBackend.open",
    "وبتونا_داشبورد_ارتيفاكت_بروتوكول_ارتيفاكت_باكيند_اكتب": "optuna_dashboard.artifact.protocol.ArtifactBackend.write",
    "وبتونا_داشبورد_ارتيفاكت_بريفيكس_ألحق_بريفيكس": "optuna_dashboard.artifact.prefix.AppendPrefix",
    "وبتونا_داشبورد_ارتيفاكت_بريفيكس_ألحق_بريفيكس_احذف": "optuna_dashboard.artifact.prefix.AppendPrefix.remove",
    "وبتونا_داشبورد_ارتيفاكت_بريفيكس_ألحق_بريفيكس_افتح": "optuna_dashboard.artifact.prefix.AppendPrefix.open",
    "وبتونا_داشبورد_ارتيفاكت_بريفيكس_ألحق_بريفيكس_اكتب": "optuna_dashboard.artifact.prefix.AppendPrefix.write",
    "وبتونا_داشبورد_ارتيفاكت_بوتو_3_بوتو_3_باكيند": "optuna_dashboard.artifact.boto3.Boto3Backend",
    "وبتونا_داشبورد_ارتيفاكت_بوتو_3_بوتو_3_باكيند_احذف": "optuna_dashboard.artifact.boto3.Boto3Backend.remove",
    "وبتونا_داشبورد_ارتيفاكت_بوتو_3_بوتو_3_باكيند_افتح": "optuna_dashboard.artifact.boto3.Boto3Backend.open",
    "وبتونا_داشبورد_ارتيفاكت_بوتو_3_بوتو_3_باكيند_اكتب": "optuna_dashboard.artifact.boto3.Boto3Backend.write",
    "وبتونا_داشبورد_ارتيفاكت_ملف_سيستيم_ملف_سيستيم_باكيند": "optuna_dashboard.artifact.file_system.FileSystemBackend",
    "وبتونا_داشبورد_ارتيفاكت_ملف_سيستيم_ملف_سيستيم_باكيند_احذف": "optuna_dashboard.artifact.file_system.FileSystemBackend.remove",
    "وبتونا_داشبورد_ارتيفاكت_ملف_سيستيم_ملف_سيستيم_باكيند_افتح": "optuna_dashboard.artifact.file_system.FileSystemBackend.open",
    "وبتونا_داشبورد_ارتيفاكت_ملف_سيستيم_ملف_سيستيم_باكيند_اكتب": "optuna_dashboard.artifact.file_system.FileSystemBackend.write",
    "وبتونا_داشبورد_ارتيفاكت_يكسيبتيونس_ارتيفاكت_نوت_فاوند": "optuna_dashboard.artifact.exceptions.ArtifactNotFound",
    "وبتونا_داشبورد_لم_بروفيدير_LLM_بروفيدير": "optuna_dashboard.llm.provider.LLMProvider",
    "وبتونا_داشبورد_لم_بروفيدير_LLM_بروفيدير_استدعاء": "optuna_dashboard.llm.provider.LLMProvider.call",
    "وبتونا_داشبورد_لم_بروفيدير_معدل_حد_يكسيديد": "optuna_dashboard.llm.provider.RateLimitExceeded",
    "وبتونا_داشبورد_لم_بروفيدير_ينفاليد_اوثينتيكاتيون": "optuna_dashboard.llm.provider.InvalidAuthentication",
    "وبتونا_داشبورد_لم_وبيني_ازور_افتح_AI": "optuna_dashboard.llm.openai.AzureOpenAI",
    "وبتونا_داشبورد_لم_وبيني_ازور_افتح_AI_استدعاء": "optuna_dashboard.llm.openai.AzureOpenAI.call",
    "وبتونا_داشبورد_لم_وبيني_افتح_AI": "optuna_dashboard.llm.openai.OpenAI",
    "وبتونا_داشبورد_لم_وبيني_افتح_AI_استدعاء": "optuna_dashboard.llm.openai.OpenAI.call",
}

OPTUNA_DASHBOARD_CONSTS = {
    "وبتونا_داشبورد_ارتيفاكت_باكوف_TYPE_تشيكينج": "optuna_dashboard.artifact.backoff.TYPE_CHECKING",
    "وبتونا_داشبورد_ارتيفاكت_بروتوكول_TYPE_تشيكينج": "optuna_dashboard.artifact.protocol.TYPE_CHECKING",
    "وبتونا_داشبورد_ارتيفاكت_بريفيكس_TYPE_تشيكينج": "optuna_dashboard.artifact.prefix.TYPE_CHECKING",
    "وبتونا_داشبورد_ارتيفاكت_بوتو_3_TYPE_تشيكينج": "optuna_dashboard.artifact.boto3.TYPE_CHECKING",
    "وبتونا_داشبورد_ارتيفاكت_ملف_سيستيم_TYPE_تشيكينج": "optuna_dashboard.artifact.file_system.TYPE_CHECKING",
    "وبتونا_داشبورد_لم_وبيني_TYPE_تشيكينج": "optuna_dashboard.llm.openai.TYPE_CHECKING",
}

IMPORT_MODULES = ['optuna_dashboard', 'optuna_dashboard.app', 'optuna_dashboard.artifact.backoff', 'optuna_dashboard.artifact.boto3', 'optuna_dashboard.artifact.exceptions', 'optuna_dashboard.artifact.file_system', 'optuna_dashboard.artifact.prefix', 'optuna_dashboard.artifact.protocol', 'optuna_dashboard.llm.openai', 'optuna_dashboard.llm.provider']
IMPORT_CHECK = r"(?<![\w.])(?:optuna_dashboard)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPTUNA_DASHBOARD_HELP = [
    "# optuna_dashboard - مكتبة optuna_dashboard للغة APL",
]

_OPTUNA_DASHBOARD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _optuna_dashboard_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPTUNA_DASHBOARD_CONSTS:
        return OPTUNA_DASHBOARD_CONSTS[word]
    if word in OPTUNA_DASHBOARD_FUNCS:
        return OPTUNA_DASHBOARD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPTUNA_DASHBOARD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPTUNA_DASHBOARD_TOKEN.sub(_optuna_dashboard_replace, text)
