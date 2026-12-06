---
name: elya-desktop-pet
description: Build complete Elya character pets with rich V3 cards, 200+ sourced memories, verified voices and natural motions. Use for 制作桌宠 or improving any character pet. Do not use for app releases.
---

# Elya 角色桌宠制作

适用于用户指定的任何虚构角色、原创角色或经本人同意的真人。每次从该角色的材料和实际模型开始，不继承其他角色的人设、声音、骨骼名称、动作角度、资源 ID 或本机路径。按「资料 → 皮肤与头像 → 角色卡 → 记忆 → 声音 → 动作 → 宠物绑定 → 实际验收」执行。

## 完成标准

- 真实可见的皮肤、独立头像和标准有效的 CCV3 3.0 角色卡。
- 丰富的人物内容、至少 20 组有区别的情境对话、6 个可选开场和 40 条有效世界书。
- **至少 200 条去重后、可追溯、有独立信息量的有效记忆。** 来源不足时继续搜集，不能降低到几十条，也不能复制改写、拆句或编造来达标。
- 声音来源、下载文件、当前绑定和实际播放一致。原版素材、参考音、合成音分别验收。
- 一至两组自然的基础动作，包含完整待机周期；单次反应结束后回到待机。
- 所有对象已在运行中的 Elya 绑定并读回。未验证或失败的项目明确列出，不能以文件写完或命令成功冒充整套完成。

## 连接与对象管理

使用运行中 Elya 随包提供的 `elya-cli`，先查 `--help`。macOS CLI 位于应用包的 `Contents/Resources/cli/darwin-arm64/`；Windows 位于安装目录。依当前运行实例确定数据通道，不硬编码开发者的用户目录。

每个命令使用 `--json`，检查退出码、错误和真实返回字段。查询按已知 ID 定向读取；列表按 `offset/limit` 与 `total/hasMore` 翻页。先读取已有角色、皮肤、音色、宠物及动作配置，更新用户指定对象，保留其他字段和当前摆放。已有对象不能通过重新导入制造同名副本。

所有业务操作走 CLI 或应用正式接口。不改 SQLite，不启动第二个 Core，不手写受管音色目录来绕过音色创建。缺命令时确认当前正式接口和支持范围，记录具体缺口。

## 1. 建立角色资料

收集官方人物资料、剧情原文、角色故事、原版台词和可靠补充资料。先确定角色版本、剧情时间点、语言和用户指定的陪伴关系，再写内容。

保存来源清单及与事实对应的原文位置。人物经历、世界设定、关系和偏好应有原作或用户材料支持。明确区分原作事实、原创设定和用户已发生的共同经历；原创陪伴场景不能写成原作事实或伪造的用户回忆。

资料应覆盖身份与时间线、关键经历、目标与冲突、能力与限制、日常习惯、审美与偏好、人物关系、说话方式、情绪变化及交往边界。围绕实际角色取材，不把所有人物套成通用的傲娇、蛋糕或工作提醒。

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

保存后读回 `sourceCardJson/avatarPath`，重新校验卡片和头像存在性。用户反馈角色卡粗糙时实际重写内容与对话，不只改名字、标签或版本号。

## 4. 至少 200 条有效记忆

角色卡、世界书和角色记忆是不同存储，不能用其中一种的数量替代另一种。记忆必须实际导入指定角色，读回有效记忆数量后才能报告达标。

每条记忆保存一项能用于后续回答的完整事实或事件：相关主体、发生背景、具体内容和必要的时间边界。事件的因果和角色感受应有材料支持。禁止把一句话拆成多条无信息量的碎片、重复释义、塞无关游戏数值、批量生成泛用偏好或编造与用户的经历。

每条使用稳定唯一 `normalizedKey`，保留 `content/importance` 和独立的来源证据记录。导入前按 key、内容和语义去重，检查人物、时间线及因果是否冲突；一条事实在多个来源重复出现仍只算一条。`importance` 按人物核心程度分配，不统一拉满。

当前导入格式为 `elya-memory` version 2。文档包含 `envelope`、`targets`、`importBatch`；`envelope.items` 中每条包含 `content/normalizedKey/importance`，`targets` 将每个 index 显式映射到真实 roleId。单批过大时按 CLI 文档大小限制分批，始终维持稳定 key 和完整来源清单。

先 `validate memory` 检查每项 `error/conflictStatus`，再 `import memory` 检查 `acceptedCount/conflictKeys/memoryIds`。已有 key 的内容需改时，读取真实 memoryId 后 `update memory`，不换 key 制造重复。使用 `list memories` 的 roleId 筛选逐页读回，确认 **至少 200 条属于该角色的有效、不同记忆**，再抽查对应事实与来源。

运行 [质量校验脚本](scripts/validate-pet-content.py)：输入独立 V3 卡、完整角色记忆包和证据清单。证据清单的 `items` 用 `normalizedKey/source/evidence` 对应每条记忆。脚本校验 V3 结构、内容数量、重复和证据覆盖；语义真实性仍需逐条核对。脚本只检查文件，不写应用数据。

## 5. 核对原版声音与实际绑定

用户要求原版、原声或角色原配音时，获取对应角色、语言和配音版本的真实音频。不要生成相似声线、给内置音色改名，或擅自改用别的配音演员。先查官方配音信息，再核对音频条目、实际台词和说话人。

优先独立 OGG/WAV/MP3。保存每条的标题、下载 URL、逐字文本、原文件、编解码参数和 SHA-256；文件名或网页标题只能作为线索。必须解码并试听，与来源页面或原作中的同一台词对照，排除错误语言、配音混剪、模仿与生成音。

[音频下载脚本](scripts/prepare-original-voices.py) 接收含 `character/language/voiceActor/catalogUrl/items` 的来源清单；每项含 `filename/title/url/text`。使用所选 Python 解释器，依赖 PyAV 与 curl；缺依赖时在仓库外任务环境安装。脚本保留原文件，转为 24 kHz 单声道 16 位 PCM WAV，保存时长与哈希，不覆盖现有素材。下载失败的条目保留失败记录，不报告获得完整语音库。

选清晰、完整的 **3～8 秒**人声，成对保存 `reference.wav/reference.txt`。按句子边界截取，原文必须与声音严格一致。原文件能播放不代表参考音合格。

下载之后必须读取角色 `voiceProfileId`，再 `get voice` 检查 `serviceInstanceId`、变体 `VoiceId/providerSpeakerId/configJson` 与真实参考来源。如果仍指向内置声线，明确是未绑定完成，不能声称已使用原版声音。也不能仅凭展示名称认定声线正确。

原版台词播放与用参考音合成新台词分别处理。用户只要原版文件时交付原文件；需要新台词的角色声线时，使用实际支持参考音的服务与正式创建能力。`clone voice` 需要真实的 `sourceAudioPath/referenceText/voiceLanguageCode/serviceInstanceId/displayName` 及授权状态；不得伪造 `hasVoiceAuthorization` 或绕过应用要求。尚不能创建时说明真实原因，保留已验证原音，不能继续用错误声线冒充。

专用音色创建后读回 profileId 和变体，更新角色绑定，并实际合成、播放一段未在原录音中的新台词。检查语言、音高、音质、发音和角色声线，保存试听文件。分别报告「原文件已核对、参考音合格、音色已创建、角色已绑定、实际播放已验证」，相似程度没有实听确认时不能承诺与原配音完全一致。

## 6. 自然动作

准备一至两组适合该角色的基础动作：放松姿态的自然待机，以及一次简短的招呼、点头或挥手。动作应有小幅呼吸、头部或重心变化；单次动作结束后回到待机。不要停留在模型默认僵直姿势。

MMD 用 VMD，VRM 用 VRMA；其他皮肤按正式能力配置。不改扩展名冒充兼容。MMD/VRM 使用动作库与动作配置链路，不使用其他格式的 `resource.skin.motion`。先读取实际模型骨骼、静止姿势、局部轴和限制，再选择或制作动作，不固定骨骼名称、角度、时长或服装部件。

`list actions` 与 `list action-configs` 接收真实格式、筛选和分页条件；已知绑定用 `get action-assignment`。自制 VMD 可用 [通用 VMD 写入器](scripts/write-vmd.py)：输入实际 `bones` 名称集合与 `motions` 计划，每个计划包含 `name/modelName/loop/boneFrames`；每帧含 `bone/frame/translation/rotation`，rotation 为已计算的归一化 XYZW 四元数。脚本只按输入写文件，不提供任何角色的默认姿态。

`import action` 后从非空 `entries` 获取完整 `packageId::actionKey`。配置创建包含 `name/format`；更新的 `bindings` 按标签包含 `actionIds/mode/interrupt/speed`。待机设置 loop，招呼设置 once；指派使用 selection=config 和真实 configId，绑定到实际皮肤 ID。检查该皮肤是否被其他宠物共享，保留用户现有对象设置。

读回绑定，观察完整待机周期并触发单次反应，检查回位、循环衔接、穿模、脚底滑动及服装/头发。情绪绑定不等于自动定时播放；循环动作预览也不能证明单次反应会回位。VMD 需用实际解析器检查帧、轨道、四元数和骨骼匹配。

## 7. 绑定与交付

宠物创建文档使用真实 `characterName`、`resource.id/type`、名称、位置、缩放和激活状态；已有宠物用 `update pet` 的部分更新，保留用户摆放。读回宠物、角色、音色、有效记忆数量和动作配置，确认它们属于同一制作任务。

在应用中检查头像、模型、动作、语音与角色对话。用人物事实、人物关系、时间线、偏好、情绪和边界问题检验记忆与人设；已有正式记忆检索证据时核对命中，没有时不能把模型猜对当作检索生效。纠正不符后再次验证。

交付可导入角色卡、头像、记忆包、来源证据、已验证声音文件、动作与简短实际效果。只报告真实结果和未完成项。发布 Skill 时仅包含通用步骤和脚本，不夹带角色实例、模型、配音、个人记忆、凭据、本机配置或整个 Elya 仓库。
