# BiliDownTrans 更新日志

## 0.1.2 (2026-12-12)

### 新增

- **转录语言全部可选**。底层 large-v3 本就支持 100 种语言（含日语与粤语），但 `Transcribe/transcribe_language` 写死 `zh` 且没有界面入口，日语视频会被硬按中文解码。语言表放在 `util/common/transcribe_languages.py`，与 `faster_whisper/tokenizer.py` 的码表一一对照，设置页下拉列出全部 100 种外加自动检测，常用语种置顶、其余按中文名排序、每项带语言码。`auto` 在 worker 里映射为 `language=None` 交给 Whisper 自动检测，质量报告会记下实际语言。
- **转录设置界面**。「设置 → 转录」新增两个下拉：转录语言与转录设备。设备此前只能改 `config.json`，现在可选自动 / 仅显卡 / 仅 CPU。

### 修复

- **文件名非法字符改回替换成下划线**。fork 早期把净化改成「删除」，与上游 2.22.x 的路径穿越防护用例冲突（18 个失败）；改回替换成 `_`，首尾空格交给 `__normalize_path` 处理。
- **修复测试配置隔离**。`test/conftest.py` 清理的是上游的配置目录名，而本项目已改成 `BiliDownTrans`，隔离失效导致读到遗留配置、2 个默认值别名用例失败；现已同步清理。

### 上游同步（合并 Bili23-Downloader 2.22.1）

把 fork 点之后的 85 个上游提交合并进来，主要带来：

- 下载分片响应与文件 MD5 校验，节点返回错误区间不再产出损坏视频；CDN 探测改用 Range GET，取消地区选择并默认优先使用 B 站分配的节点。
- 登录 Cookie 与 MCP 访问令牌改为加密存储（Windows DPAPI / Linux 密钥环 / macOS 钥匙串）；导出配置不再带登录态。
- 未登录或登录失效时下载音视频先弹确认，避免画质被静默降到 480P。
- 下载列表搜索与筛选、已完成列表滚动到底分批加载、排序改在源模型中进行；可设置并行 FFmpeg 合并任务数。
- 解析记录按标题/链接搜索与类型筛选、解析列表标出已下载条目；网络问题与 412 风控给出具体说明。
- 弹幕文件后缀可自定义或隐藏；命名规则时间变量不再让文件名带冒号；MKV 封面改为附件嵌入。
- 打包产物 --self-check 自检与 CI 门禁；启动退出、剪贴板、代理隧道连接池等修复。

配置格式版本由 2203 升到 2220，旧配置会在启动时执行上游的 CDN 节点列表合并迁移。BiliDownTrans 自有的 2201/2202/2203 迁移门禁保留。

保留的 fork 改造：内置转录流水线与 `Transcribe/device`、CRLF+GBK 启动脚本、关闭启动自动检查更新、`av==16.1.0` 与 CUDA 可再发行包依赖、本项目的版本与文档身份。
## 0.1.1 (2026-10-30)

### 修复

- **转录直接失败（退出码 1）**：`av` 装到 19.x 后 `av.open()` 不再接受 `metadata_errors` 参数，而 `faster_whisper/audio.py` 仍在传它。依赖锁到 `av==16.1.0` —— `faster-whisper` 只声明 `av>=11` 没有上限，不锁就会漂。
- **推理时报 `cublas64_12.dll is not found`**：ctranslate2 的 wheel 自带 cuDNN，但不带 cuBLAS 与 CUDA Runtime。改用 PyPI 可再发行包 `nvidia-cublas-cu12` / `nvidia-cuda-runtime-cu12`，并在加载 ctranslate2 之前把 DLL 显式装入进程（`add_dll_directory` 对普通 `LoadLibrary` 不起作用）。
- **双击启动器报「系统找不到指定的路径」外加一串 `'f'`、`'el'`、`'nul' 不是命令」**：`BiliDownTransLauncher.cmd` 是 LF 换行，而 cmd.exe 按字节定位正在执行的批处理，会把下一行的开头接到本行末尾。文件改为 CRLF + GBK，并在 `.gitattributes` 里钉住 `eol=crlf`，避免检出时又被转回去。
- **每次启动都记一条「检查更新失败」**：缺 `verhub-sdk`，已补进 `requirements.txt` 与 `pyproject.toml`。
- **启动脚本硬编码 `--python 3.12`**：机器上若只装了 32 位的 3.12，PySide6 没有 win32 wheel，重建环境必然失败。改为让 uv 自选 64 位解释器。

### 新增

- **显卡不可用时给出具体原因**。以前界面只显示「转录进程退出码：1」，看不出是显卡的事；现在会明确提示未检测到 NVIDIA 显卡，并说明笔记本电池供电可能已关闭独显。
- **转录设备策略 `Transcribe/device`**：
  - `auto`（默认）—— 有显卡走 GPU，没有就退回 CPU（int8），慢但能出字幕
  - `cuda` —— 强制 GPU，看不到显卡直接报错，不静默降级
  - `cpu` —— 强制 CPU
- **关闭启动时的自动检查更新**。原更新通道登记的是上游 Bili23-Downloader，却拿来比对本项目的版本号，结果恒为「有新版本」，每次启动都弹一个无关项目的更新窗。设置页的手动「检查更新」保留。

### 注意

- Windows GPU 转录现在依赖 `nvidia-cublas-cu12` 与 `nvidia-cuda-runtime-cu12`（合计约 800 MB），首次安装会慢；从 PyPI 官方源下大包容易卡住，建议换国内镜像源。
- `Transcribe/device` 目前没有设置界面入口，需要改 `config.json`。
