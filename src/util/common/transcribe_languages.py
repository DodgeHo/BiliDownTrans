"""
faster-whisper large-v3 的语言码表与中文显示名。

码表与 faster_whisper/tokenizer.py 的 _LANGUAGE_CODES 一致，共 100 种
（Whisper 原本 99 种，large-v3 新增 yue 粤语）。这里刻意不 import faster_whisper：
设置页画下拉框时不应依赖转录子进程那套重依赖，而且这张表只是 tokenizer 常量的镜像。

设置页用 TRANSCRIBE_LANGUAGE_CODES 做 OptionsValidator，用
TRANSCRIBE_LANGUAGE_TEXTS 做 ComboBox 的显示文本，两者顺序必须一致。
"""

# ISO 639 语言码 -> 中文名
_LANGUAGE_NAMES = {
    "af": "南非荷兰语",
    "am": "阿姆哈拉语",
    "ar": "阿拉伯语",
    "as": "阿萨姆语",
    "az": "阿塞拜疆语",
    "ba": "巴什基尔语",
    "be": "白俄罗斯语",
    "bg": "保加利亚语",
    "bn": "孟加拉语",
    "bo": "藏语",
    "br": "布列塔尼语",
    "bs": "波斯尼亚语",
    "ca": "加泰罗尼亚语",
    "cs": "捷克语",
    "cy": "威尔士语",
    "da": "丹麦语",
    "de": "德语",
    "el": "希腊语",
    "en": "英语",
    "es": "西班牙语",
    "et": "爱沙尼亚语",
    "eu": "巴斯克语",
    "fa": "波斯语",
    "fi": "芬兰语",
    "fo": "法罗语",
    "fr": "法语",
    "gl": "加利西亚语",
    "gu": "古吉拉特语",
    "ha": "豪萨语",
    "haw": "夏威夷语",
    "he": "希伯来语",
    "hi": "印地语",
    "hr": "克罗地亚语",
    "ht": "海地克里奥尔语",
    "hu": "匈牙利语",
    "hy": "亚美尼亚语",
    "id": "印度尼西亚语",
    "is": "冰岛语",
    "it": "意大利语",
    "ja": "日语",
    "jw": "爪哇语",
    "ka": "格鲁吉亚语",
    "kk": "哈萨克语",
    "km": "高棉语",
    "kn": "卡纳达语",
    "ko": "韩语",
    "la": "拉丁语",
    "lb": "卢森堡语",
    "ln": "林加拉语",
    "lo": "老挝语",
    "lt": "立陶宛语",
    "lv": "拉脱维亚语",
    "mg": "马达加斯加语",
    "mi": "毛利语",
    "mk": "马其顿语",
    "ml": "马拉雅拉姆语",
    "mn": "蒙古语",
    "mr": "马拉地语",
    "ms": "马来语",
    "mt": "马耳他语",
    "my": "缅甸语",
    "ne": "尼泊尔语",
    "nl": "荷兰语",
    "nn": "新挪威语",
    "no": "挪威语",
    "oc": "奥克语",
    "pa": "旁遮普语",
    "pl": "波兰语",
    "ps": "普什图语",
    "pt": "葡萄牙语",
    "ro": "罗马尼亚语",
    "ru": "俄语",
    "sa": "梵语",
    "sd": "信德语",
    "si": "僧伽罗语",
    "sk": "斯洛伐克语",
    "sl": "斯洛文尼亚语",
    "sn": "绍纳语",
    "so": "索马里语",
    "sq": "阿尔巴尼亚语",
    "sr": "塞尔维亚语",
    "su": "巽他语",
    "sv": "瑞典语",
    "sw": "斯瓦希里语",
    "ta": "泰米尔语",
    "te": "泰卢固语",
    "tg": "塔吉克语",
    "th": "泰语",
    "tk": "土库曼语",
    "tl": "他加禄语",
    "tr": "土耳其语",
    "tt": "鞑靼语",
    "uk": "乌克兰语",
    "ur": "乌尔都语",
    "uz": "乌兹别克语",
    "vi": "越南语",
    "yi": "意第绪语",
    "yo": "约鲁巴语",
    "zh": "中文（普通话）",
    "yue": "粤语",
}

# 与 faster_whisper/tokenizer.py 的 _LANGUAGE_CODES 对照；改动时两边一起核
_WHISPER_CODES = (
    "af", "am", "ar", "as", "az", "ba", "be", "bg", "bn", "bo",
    "br", "bs", "ca", "cs", "cy", "da", "de", "el", "en", "es",
    "et", "eu", "fa", "fi", "fo", "fr", "gl", "gu", "ha", "haw",
    "he", "hi", "hr", "ht", "hu", "hy", "id", "is", "it", "ja",
    "jw", "ka", "kk", "km", "kn", "ko", "la", "lb", "ln", "lo",
    "lt", "lv", "mg", "mi", "mk", "ml", "mn", "mr", "ms", "mt",
    "my", "ne", "nl", "nn", "no", "oc", "pa", "pl", "ps", "pt",
    "ro", "ru", "sa", "sd", "si", "sk", "sl", "sn", "so", "sq",
    "sr", "su", "sv", "sw", "ta", "te", "tg", "th", "tk", "tl",
    "tr", "tt", "uk", "ur", "uz", "vi", "yi", "yo", "zh", "yue",
)

# 自动检测置顶，接着是 B 站内容里最常见的几种，其余按中文名排，便于在长列表里找
_PRIORITY = ("zh", "en", "ja", "yue", "ko")

assert set(_LANGUAGE_NAMES) == set(_WHISPER_CODES), "语言表与 faster-whisper 码表不一致"

_REST = sorted(
    (code for code in _WHISPER_CODES if code not in _PRIORITY),
    key = lambda code: _LANGUAGE_NAMES[code]
)

TRANSCRIBE_LANGUAGE_CODES = ("auto", *_PRIORITY, *_REST)
TRANSCRIBE_LANGUAGE_TEXTS = tuple(
    "自动检测" if code == "auto" else f"{_LANGUAGE_NAMES[code]} ({code})"
    for code in TRANSCRIBE_LANGUAGE_CODES
)
