---
name: elya-desktop-pet
description: Build rich Elya character pets with full V3 cards, 200+ meaningful memories, character voices and natural motions. Use for 制作桌宠 or improving any character pet. Do not use for app releases.
---

# Elya 角色桌宠制作

适用于用户指定的任何虚构角色、原创角色或经本人同意的真人。每次从该角色的材料和实际模型开始，不继承其他角色的人设、声音、骨骼名称、动作角度、资源 ID 或本机路径。按「资料 → 皮肤与头像 → 角色卡 → 记忆 → 声音 → 动作 → 宠物绑定」制作完整桌宠。

## 制作标准

- **完整外形：**可正常显示的角色皮肤、完整纹理和独立头像。模型、头像与所选角色和版本一致。
- **丰满人设：**完整的 CCV3 3.0 角色卡，具体写出经历、动机、关系、语言习惯和不同情绪下的反应；至少 20 组不同情境的对话、6 个不同场景的开场和 40 条有实际内容的世界书。
- **至少 200 条有效记忆：**逐条制作有来源、有独立信息量、能帮助角色回答问题的完整事实或事件，并导入该角色。来源不足时继续搜集，不能降低到几十条，也不能复制改写、拆句或编造凑数。
- **角色自己的声音：**有原版配音的角色，默认下载指定角色、语言和配音演员的原版录音，制作清晰的 3～8 秒参考音，正式克隆出能说新台词的独立音色，并绑定到角色；用户另有指定时遵循其选择。不得用内置声线改名、默认音色或生成的相似声音代替。
- **自然动作：**制作一至两组适合实际模型的基础动作，至少包含放松且连续的待机和一次简短反应。待机有轻微呼吸、头部或重心变化，反应结束回到待机，避免僵直、滑步和明显穿模。
- **完整成品：**皮肤、头像、角色卡、记忆、音色和动作组成同一个可使用的宠物，附可导入的资源与来源。不能把下载素材、空配置或几项已完成的内容当作整套桌宠。

以上是实际要制作出的内容。数量只是最低要求：记忆要有信息，人设要有层次，对话要有角色特点，声音要属于指定角色，动作要适合模型。发现内容粗糙或缺项时直接补做，不以清单、校验报告或“命令成功”替代制作。

## 连接与对象管理

使用运行中 Elya 随包提供的 `elya-cli`，先查 `--help`。macOS CLI 位于应用包的 `Contents/Resources/cli/darwin-arm64/`；Windows 位于安装目录。依当前运行实例确定数据通道，不硬编码开发者的用户目录。

每个命令使用 `--json`，按真实返回字段取得资源 ID 和错误信息。查询按已知 ID 定向读取；列表按 `offset/limit` 与 `total/hasMore` 翻页。先读取已有角色、皮肤、音色、宠物及动作配置，更新用户指定对象，保留其他字段和当前摆放。已有对象不能通过重新导入制造同名副本。

所有业务操作走 CLI 或应用正式接口。不改 SQLite，不启动第二个 Core，不手写受管音色目录来绕过音色创建。缺命令时确认当前正式接口和支持范围，记录具体缺口。

## 1. 建立角色资料

收集官方人物资料、剧情原文、角色故事、原版台词和可靠补充资料。先确定角色版本、剧情时间点、语言和用户指定的陪伴关系，再写内容。

保存来源清单及与事实对应的原文位置。人物经历、世界设定、关系和偏好应有原作或用户材料支持。明确区分原作事实、原创设定和用户已发生的共同经历；原创陪伴场景不能写成原作事实或伪造的用户回忆。

资料应覆盖身份与时间线、关键经历、目标与冲突、能力与限制、日常习惯、审美与偏好、人物关系、说话方式、情绪变化及交往边界。围绕实际角色取材，不套用其他角色的设定、偏好或通用陪伴模板。

## 2. 皮肤与头像

从实际素材发布页或用户文件获取模型，保存来源和完整依赖。MMD 的 PMX/PMD 与纹理一起保留，直接导入，不强制转 VRM；其他皮肤按 Elya 实际支持格式处理。照片皮肤必须真实透明，不能用白底冒充抠图。

先用 `detect skin` 检查 `filePaths`，再 `import skin`。导入文档包含实际 `type/filePaths/coverMode/muteAudio/titleOverride`；路径使用绝对路径。取得非空 `items` 中的资源 ID，`get skin` 核对类型、文件、依赖和模型选择。ZIP 文件名乱码时检查原包与解压结果，不随意重命名破坏纹理引用。

头像需辨认清楚、与角色一致。用 `import character-avatar` 的 `sourcePath` 导入真实图片，将返回的 `avatarPath` 保存到角色，另为卡片设置有效 icon/main 图像资产。皮肤封面存在不能替代角色头像绑定。

## 3. 丰富的 V3 角色卡

遵循 [CCV3 3.0 规范](https://github.com/kwaroran/character-card-spec-v3/blob/main/SPEC_V3.md)。完整填写身份、时间点、外观仪态、经历、性格层次、价值观、关系、喜恶、语言风格、当前场景和行为边界。描述角色在不同处境下如何反应，避免堆形容词、简介式背景或重复提示词。

写至少 20 组不同情境的对话，覆盖日常、专业话题、玩笑、分歧、失落、信任、追问和边界；对话应体现语言特点与性格变化，不能只替换称呼。准备至少 6 个不同场景的可选开场。编写至少 40 条能被具体关键词检索的世界书，覆盖角色经历、重要人物、地点、能力和时间线。

必填字段按规范完整保留，包括 `group_only_greetings`；无群聊开场时为空数组。世界书条目包含 `keys/content/extensions/enabled/insertion_order/use_regex`，不得只有标题。补齐资产、创作者说明、版本、标签与来源。

应用内卡片用有效且轻量的图像 URI，不把头像 base64 塞入模型上下文。需要便携卡时生成标准 PNG 或 CHARX，随包包含头像并检查资产 URI；CHARX 的内嵌 URI 按规范使用 `embeded://`。不得将本机绝对路径当成可分发头像。

先 `inspect character` 校验独立卡片，要求 `status=supported`、`format=ccv3`、`specVersion=3.0` 且 `issues` 为空。新角色再 `validate character`、`import character`；已有角色先 `get character`，保存完整 DTO 后 `update character`，保留角色 ID、头像、语音及用户设置。

保存角色的 `sourceCardJson/avatarPath`，让头像和完整卡片在应用中可用。用户反馈角色卡粗糙时实际重写内容与对话，不只改名字、标签或版本号。

## 4. 至少 200 条有效记忆

角色卡、世界书和角色记忆是不同存储，不能用其中一种的数量替代另一种。必须制作至少 200 条有效记忆并实际导入指定角色，不能停在材料清单或待导入文件。

每条记忆保存一项能用于后续回答的完整事实或事件：相关主体、发生背景、具体内容和必要的时间边界。事件的因果和角色感受应有材料支持。禁止把一句话拆成多条无信息量的碎片、重复释义、塞无关游戏数值、批量生成泛用偏好或编造与用户的经历。

每条使用稳定唯一 `normalizedKey`，保留 `content/importance` 和独立的来源证据记录。导入前按 key、内容和语义去重，检查人物、时间线及因果是否冲突；一条事实在多个来源重复出现仍只算一条。`importance` 按人物核心程度分配，不统一拉满。

当前导入格式为 `elya-memory` version 2。文档包含 `envelope`、`targets`、`importBatch`；`envelope.items` 中每条包含 `content/normalizedKey/importance`，`targets` 将每个 index 显式映射到真实 roleId。单批过大时按 CLI 文档大小限制分批，始终维持稳定 key 和完整来源清单。

先 `validate memory` 处理每项 `error/conflictStatus`，再 `import memory`，按 `acceptedCount/conflictKeys/memoryIds` 处理未导入项。已有 key 的内容需改时，读取真实 memoryId 后 `update memory`，不换 key 制造重复。使用 `list memories` 的 roleId 筛选读取现有内容，继续补足缺少的事实和事件，使该角色实际拥有 **至少 200 条有效、不同记忆**。

[内容辅助脚本](scripts/validate-pet-content.py) 可帮助发现 V3 结构缺项、数量不足、重复和来源遗漏。输入独立 V3 卡、完整角色记忆包和证据清单；证据清单的 `items` 用 `normalizedKey/source/evidence` 对应每条记忆。脚本不制作内容、不判断语义真实性，也不写应用数据；发现缺项后仍需继续搜集、撰写和导入。

## 5. 制作角色声音

有原版配音的角色，按「下载原声 → 制作参考音 → 正式克隆 → 绑定角色」做完整声音。获取对应角色、语言和配音版本的真实音频，不生成相似声线、不用内置音色改名，也不擅自换配音演员。先查官方配音信息，再选择该说话人的原版台词素材。

优先独立 OGG/WAV/MP3。保存每条的标题、下载 URL、逐字文本和原文件。选择与原作台词对应、语言和说话人正确的清晰录音，排除配音混剪、模仿与生成音。

[音频下载脚本](scripts/prepare-original-voices.py) 接收含 `character/language/voiceActor/catalogUrl/items` 的来源清单；每项含 `filename/title/url/text`。执行 `python scripts/prepare-original-voices.py <来源清单.json> <输出目录>`，使用所选 Python 解释器，依赖 PyAV 与 curl；缺依赖时在仓库外任务环境安装。脚本保留原文件，转为 24 kHz 单声道 16 位 PCM WAV，保存时长与哈希，不覆盖现有素材。下载或解码失败时，将具体条目和错误写入 `原版语音清单.json` 并以失败状态退出，不能报告获得完整语音库。

选清晰、完整的 **3～8 秒**人声，成对保存 `reference.wav/reference.txt`。按句子边界截取，原文必须与声音严格一致；避免伴奏、其他人声、残句和明显噪声。

内置音色与本地克隆模型是两回事：内置音色是现成声线，本地模型可以使用下载的原版参考音克隆角色声音。用户要求下载原声、克隆并替换内置音色时，直接使用现有支持克隆的模型完成，不因此要求用户新增云服务或再次选择服务。仅在用户明确排除本地合成模型时，才遵循其外部服务选择。

使用 `list tts-services` 中实际启用且支持参考音克隆的服务。当前受管克隆支持 OmniVoice、Qwen3-TTS 和 ZipVoice；使用返回的真实 serviceInstanceId，不能只按展示名称挑服务。沿用会话中已经明确的操作授权和服务选择，不重复申请同一授权。

原版台词文件与能合成新台词的音色是两种产物。用户只要原版文件时交付原文件；制作角色桌宠时继续完成独立音色。创建克隆文档，填写真实的 `sourceAudioPath/referenceText/voiceLanguageCode/serviceInstanceId/displayName` 及授权状态，执行 `clone voice <clone.json> --json`；不得伪造 `hasVoiceAuthorization` 或绕过应用要求。

克隆依赖运行中应用资源目录下的 `tools/ffmpeg/bin/ffmpeg`，Windows 对应 `ffmpeg.exe`。出现 `voice_clone.ffmpeg_missing` 时，补齐该应用所用的 FFmpeg 可执行文件及其运行依赖，再继续正式克隆；系统 PATH 有 FFmpeg 不能替代接口要求的资源路径。不要手写受管克隆目录或改用内置声线绕过失败。

从克隆结果取得 profileId，用 `get voice` 获取该独立音色的变体；受管克隆的 `VoiceId/providerSpeakerId` 应属于 `clone_` 音色。读取目标角色完整 DTO，把 `voiceProfileId` 和 `voiceName` 更新为克隆 profileId，再执行 `update character`，保留头像、人设、记忆和用户设置。仅下载文件、创建音色或修改展示名称都没有完成角色声音，必须继续完成绑定。

成品音色应能合成新台词，语言正确、发音清楚、音质干净，并保留角色声线特点。声音部分的交付包括原版录音、成对参考音、独立克隆音色和已切换的角色绑定，先把这些内容完整做成。

## 6. 自然动作

准备一至两组适合该角色的基础动作：放松姿态的自然待机，以及一次简短的招呼、点头或挥手。动作应有小幅呼吸、头部或重心变化；单次动作结束后回到待机。不要停留在模型默认僵直姿势。

MMD 用 VMD，VRM 用 VRMA；其他皮肤按正式能力配置。不改扩展名冒充兼容。MMD/VRM 使用动作库与动作配置链路，不使用其他格式的 `resource.skin.motion`。先读取实际模型骨骼、静止姿势、局部轴和限制，再选择或制作动作，不固定骨骼名称、角度、时长或服装部件。

`list actions` 与 `list action-configs` 接收真实格式、筛选和分页条件；已知绑定用 `get action-assignment`。自制 VMD 可用 [通用 VMD 写入器](scripts/write-vmd.py)：输入实际 `bones` 名称集合与 `motions` 计划，每个计划包含 `name/modelName/loop/boneFrames`；每帧含 `bone/frame/translation/rotation`，rotation 为已计算的归一化 XYZW 四元数。脚本只按输入写文件，不提供任何角色的默认姿态。

`import action` 后从非空 `entries` 获取完整 `packageId::actionKey`。配置创建包含 `name/format`；更新的 `bindings` 按标签包含 `actionIds/mode/interrupt/speed`。待机设置 loop，招呼设置 once；指派使用 selection=config 和真实 configId，绑定到实际皮肤 ID。检查该皮肤是否被其他宠物共享，保留用户现有对象设置。

制作时针对实际模型调整动作幅度、骨骼和时长，处理待机衔接、反应回位、脚底滑动及服装/头发穿模。情绪绑定不等于自动定时播放；单次反应必须采用 once 并回到 loop 待机。VMD 的帧、轨道、四元数和骨骼应与实际模型匹配。

## 7. 绑定与交付

宠物创建文档使用真实 `characterName`、`resource.id/type`、名称、位置、缩放和激活状态；已有宠物用 `update pet` 的部分更新，保留用户摆放。将本次制作的皮肤、角色、音色、记忆和动作绑定到同一个宠物，让各部分实际可用。

成品应能结合人物经历、关系、偏好和时间线回答问题，在不同情绪下保持人物特点，并使用所制作的头像、模型、动作与声音。内容缺少或表现粗糙时补充人物材料、重写对话、调整音色或动作，实际改善成品。

交付可导入角色卡、头像、记忆包、来源证据、声音文件、动作与简短使用说明。说明实际做成的内容及仍缺少的部分，不把制作报告当作桌宠成品。发布 Skill 时仅包含通用步骤和脚本，不夹带角色实例、模型、配音、个人记忆、凭据、本机配置或整个 Elya 仓库。

## 8. 更新 Skill 与同步 GitHub

用户要求更新并发布本 Skill 时，把修改同步到已经指定的 Skill 仓库，提交并推送 GitHub。沿用已有 Git 认证和当前会话明确的发布授权，不另行发起 GitHub OAuth，也不重复询问已经确定的目标仓库。

按工作区 Git 规则先同步远端，只提交本 Skill 的通用文档与脚本。项目中的 Skill 目录与仓库中的对应文件保持一致；其他任务的改动原样保留。最终提供 GitHub 仓库链接和实际提交号。

默认直接通过 GitHub 交付 Skill。仅在用户明确要求时生成 ZIP、下载包或其他额外交付物。
