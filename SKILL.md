---
name: elya-desktop-pet
description: Build Elya pets with rich V3 cards, 200+ memories, dedicated voices and motions. Use for desktop pet creation or improvements. Do not use for Elya app releases.
---

# Elya Character Pet Creation

Create pets for characters from games, animation, film, television, or novels; original characters; historical figures based on public sources; and real people using materials they consented to provide. Choose the workflow from the actual information, voice recordings, and skin format. Do not reuse another character's personality, voice, bone names, motion angles, resource IDs, or machine paths.

Complete the sequence: research → skin and avatar → character card → memories → voice → motions → pet bindings.

## Quality requirements

- **Complete appearance:** a working skin with all required textures and animation dependencies, plus a separate avatar matching the character and selected version.
- **Rich characterization:** a complete CCV3 3.0 card covering history, motivations, relationships, speech, and emotional reactions; at least 20 distinct example conversations, 6 openings in different situations, and 40 substantive worldbook entries.
- **At least 200 useful memories:** individually sourced facts, events, or explicitly identified original settings with independent information that helps the character answer questions. Continue research when sources are insufficient. Do not inflate counts through paraphrases, fragments, duplication, or invented facts.
- **A dedicated voice:** for characters with original voice acting, download the specified character, language, and actor's original recordings; prepare a clear 3–8 second reference; create an independent clone that can speak new lines; and bind it to the character. Follow explicit user alternatives. Do not rename a built-in voice or substitute a default or generated imitation.
- **Natural motions:** one or two basic motion sets appropriate to the skin and body, including continuous idle and a brief reaction returning to idle. Include suitable breathing, blinking, head or weight shifts. Avoid rigidity, foot sliding, and clipping. Do not force humanoid bones or gestures onto other body forms.
- **A usable finished pet:** skin, avatar, card, memories, voice, and motions bound together, with importable resources and provenance. Downloaded assets or partial configurations are not a complete pet.

Counts are minimums, not substitutes for quality. Improve thin content, generic conversations, mismatched voices, or rough motion rather than replacing the finished pet with a checklist or successful-command report.

## 0. Choose the workflow

Establish the work or identity, exact version, story time, language, requested relationship, and appearance. Reuse supplied information and choose ordinary unspecified details. Clarify ambiguous identities or conflicting settings without repeating a full questionnaire for every character.

Use original sources for fictional characters, a coherent setting for original characters, consented materials for real people, and reliable historical records for historical figures. Missing official models or voices require the appropriate appearance or voice branch, not a default replacement.

Apply the same quality requirements to each kind of character. Do not promise that every subject has existing models, original recordings, or enough public information. Create compatible assets when needed. If explicitly requested assets or formats are unavailable, identify the gap instead of silently replacing them or lowering the content requirements.

## Connection and object management

Use the running application's bundled `elya-cli`; read `--help` first. On macOS, find it under the application bundle's `Contents/Resources/cli/darwin-arm64/`; on Windows, use the installation directory. Determine the data channel from the running instance. Do not hardcode developer user directories.

Use `--json` and inspect real response fields for IDs and errors. Read known objects directly by ID. Paginate lists with `offset/limit` and `total/hasMore`. Read existing characters, skins, voices, pets, and motion configurations before updating the selected objects. Preserve unrelated fields and placement. Do not reimport existing objects to create duplicate names.

Perform business operations through CLI or official application interfaces. Do not edit SQLite, start a second Core, or bypass voice creation by writing managed voice directories. When a command is absent, establish the current official interface and report the specific gap.

## 1. Research the character

- Fictional characters: use official profiles, original text or scripts, story dialogue, character stories, interviews, and reliable supplements. Keep adaptations, routes, and incompatible timelines separate.
- Original characters: develop the user's setting into a complete identity, world, history, relationships, goals, preferences, and behavior rules in a referenceable setting document. Creating requested original content is part of the task; do not label it as an existing work's canon.
- Real people: use photos, recordings, statements, and records they consented to provide. Include only supported experiences, relationships, and preferences. Do not invent private facts or shared experiences with the user.
- Historical figures: distinguish documented history, disputed material, and companionship settings created for the pet. Present a character interpretation without claiming to reproduce a person or know their private thoughts.

Keep a source list and precise evidence locations. Support history, world settings, relationships, and preferences with original or user-provided materials. Separate canon, original settings, and actual shared experiences. Do not turn invented companionship scenes into canon or false user memories.

Cover identity and timeline, important experiences, goals and conflicts, abilities and limits, habits, aesthetics, preferences, relationships, speech, emotional changes, and interpersonal boundaries. Research the actual character instead of applying another character's traits or a generic companion template.

## 2. Skin and avatar

Respect the requested appearance. Supported types include `mmd`, `vrm`, `glb`, `live2d`, `spine`, `image`, `png-sequence`, `png-role`, `transparent-video`, `video-role`, `sprite-atlas`, `shimeji`, and `web-pet`. Determine the type from `detect skin` and the file structure, not the character's source.

Acquire 3D models from their actual release pages or user files, preserving bones, textures, materials, and animation dependencies. Import MMD PMX/PMD with textures directly rather than forcing VRM conversion. Preserve VRM/GLB rigs and animation. Keep Live2D/Spine configuration, textures, motions, and expressions; a screenshot is not a model.

When the format is unspecified, prefer faithful, high-quality MMD assets with complete textures and motion dependencies for configurable 3D presentation. Compare actual quality, resemblance, usable motions, and production cost. Choose another format when it produces better results and explain why. This preference must not limit the entire workflow to MMD or justify poor, incomplete, or mismatched models.

Without a usable 3D model, create a permitted 2D appearance, transparent photo, or animation. A static `image` skin does not provide idle and reaction motions; create compatible sequences, `png-role`, or other animated resources when animation is required. Photos must have true transparency. Do not describe a 2D appearance as a finished 3D model.

Run `detect skin` with actual `filePaths`, then `import skin` using `type/filePaths/coverMode/muteAudio/titleOverride` and absolute paths. Obtain IDs from nonempty `items`; use `get skin` to verify type, files, dependencies, and model selection. Inspect the original archive and extraction when ZIP names are garbled; do not rename files blindly and break texture references.

Import a recognizable matching image through `import character-avatar` using `sourcePath`, and save the returned `avatarPath` on the character. Also provide valid icon/main image assets for the card. A skin cover does not replace a bound character avatar.

## 3. Rich V3 character card

Follow the [CCV3 3.0 specification](https://github.com/kwaroran/character-card-spec-v3/blob/main/SPEC_V3.md). Fully describe identity, time, appearance, manner, history, personality layers, values, relationships, preferences, speech, current situation, and boundaries. Explain reactions in concrete circumstances rather than stacking adjectives or repeating prompts.

Write at least 20 different example conversations covering daily life, specialist topics, humor, disagreement, distress, trust, questions, and boundaries. Demonstrate characteristic speech and emotional changes, not merely different forms of address. Provide at least 6 openings in different scenes and 40 keyword-searchable worldbook entries about history, people, places, abilities, and timelines.

Preserve every required field, including `group_only_greetings` as an empty array when unused. Worldbook entries include `keys/content/extensions/enabled/insertion_order/use_regex`, not just titles. Complete assets, creator notes, version, tags, and sources.

Use valid lightweight image URIs in application cards; do not put avatar base64 into model context. For portable cards, produce standard PNG or CHARX with included avatar assets and checked URIs. CHARX uses the specification's `embeded://` URI spelling. Developer absolute paths are not distributable assets.

Run `inspect character` on the standalone card; require `status=supported`, `format=ccv3`, `specVersion=3.0`, and no `issues`. For new characters, run `validate character` and `import character`. For existing characters, use `get character` and `update character` with the complete DTO, preserving ID, avatar, voice, and user settings.

Save `sourceCardJson/avatarPath` so the full card and avatar are usable in the application. If the user reports poor characterization, rewrite substantive content and dialogue instead of changing only names, tags, or version.

## 4. At least 200 useful memories

Character cards, worldbooks, and character memories are separate stores. Counts in one cannot substitute for another. Create and actually import at least 200 useful memories into the target character rather than stopping at a source list or import file.

Each memory records a complete fact or event useful in later answers, with relevant subjects, context, specifics, and time boundaries. Support causality and feelings with evidence. Do not split sentences into empty fragments, duplicate paraphrases, add irrelevant game statistics, mass-produce generic preferences, or invent experiences with the user.

For fictional and historical subjects, prioritize original or historical facts and continue researching dialogue, side stories, and relationships when needed. Add original settings only when the user permits them, clearly marked as original. For real people, use provided or consented materials and report insufficient evidence honestly.

For original characters, first create a sufficiently rich, coherent setting document, then derive at least 200 distinct setting and background memories. Cite specific paragraphs and mark their original status. Do not rewrite one setting dozens of times or record future chat scenes as past user experiences.

Assign stable unique `normalizedKey` values and keep `content/importance` with independent source evidence. Deduplicate by key, text, and meaning; check subjects, timelines, and causality. A fact repeated across sources counts once. Set importance according to relevance rather than maximizing every score.

Use the current `elya-memory` version 2 format with `envelope`, `targets`, and `importBatch`. Each `envelope.items` entry contains `content/normalizedKey/importance`; `targets` explicitly maps each index to a real roleId. Split oversized batches according to CLI limits while retaining stable keys and complete provenance.

Run `validate memory`, resolve every `error/conflictStatus`, then `import memory`. Inspect `acceptedCount/conflictKeys/memoryIds` and resolve rejected items. Update existing keys through their actual memoryId using `update memory`; do not change keys to create duplicates. Query `list memories` with the roleId filter and continue until the character actually has at least 200 useful distinct memories.

The [content validation script](scripts/validate-pet-content.py) checks V3 structure, minimum counts, duplicates, and missing provenance. Supply a standalone V3 card, complete memory package, and evidence list whose `items` map `normalizedKey/source/evidence` to each memory. The script neither creates content nor proves semantic truth or writes application data. Resolve identified gaps through research, writing, and import.

## 5. Character voice

For originally voiced characters, complete original recording download → reference preparation → official cloning → character binding. Match the character, language, and actor. Check official cast information before selecting original lines. Do not generate an imitation, rename a built-in voice, or silently replace the actor.

For novels, original characters, or other unvoiced subjects, use user-provided audio or suitable reference material following the requested voice direction. Establish an independent voice and label it as selected or original rather than official. Do not claim description-based voice generation is available when the application has not connected it. For real people, use consented recordings without imposing official cast or catalog fields.

Process existing user audio directly; uploading it to a website is not required. The downloader is for online original recordings. Record truthful provenance for local and original audio without fabricating actors or official URLs.

Prefer separate OGG/WAV/MP3 files. Preserve each title, download URL, exact transcript, and original file. Select clear recordings with the correct language and speaker; exclude compilations, impersonations, and generated audio.

The [audio preparation script](scripts/prepare-original-voices.py) takes a source manifest with `character/language/voiceActor/catalogUrl/items`; each item has `filename/title/url/text`. Run `python scripts/prepare-original-voices.py <manifest.json> <output-directory>` with the chosen interpreter and PyAV plus curl. Install missing dependencies in an external task environment. The script preserves originals, writes 24 kHz mono 16-bit PCM WAV, and records durations and hashes without overwriting assets. Download or decode errors are recorded in the output manifest and cause failure; do not report a complete library after a partial failure.

Select clear, complete speech lasting **3–8 seconds**, saving matching `reference.wav/reference.txt`. Cut at sentence boundaries; the transcript must exactly match the audio. Avoid music, other voices, incomplete sentences, and substantial noise.

Built-in voices and local cloning models are different: the model can clone downloaded original references. When the user requests replacing a built-in voice with an original clone, use an available cloning model without demanding another cloud service or another service choice. Respect external service preferences when the user explicitly excludes local synthesis.

Use an actually enabled reference-cloning service from `list tts-services`. Managed cloning currently supports OmniVoice, Qwen3-TTS, and ZipVoice. Use the returned serviceInstanceId rather than choosing by display name alone. Reuse established authorization and service choices.

Original line files and voices that synthesize new lines are separate deliverables. Deliver originals when only files are requested; complete the independent voice for a pet. Fill `sourceAudioPath/referenceText/voiceLanguageCode/serviceInstanceId/displayName` and the actual authorization status, then run `clone voice <clone.json> --json`. Do not falsify `hasVoiceAuthorization` or bypass application requirements.

Cloning uses `tools/ffmpeg/bin/ffmpeg` under the running application's resource directory, or `ffmpeg.exe` on Windows. On `voice_clone.ffmpeg_missing`, supply that executable and dependencies in the path used by the application before continuing. A system PATH installation is not a substitute. Do not bypass failure through managed-directory writes or built-in voices.

Obtain profileId from the clone result; use `get voice` to inspect variants. Managed clone `VoiceId/providerSpeakerId` belongs to a `clone_` voice. Read the complete character DTO, set `voiceProfileId` and `voiceName` to the clone profileId, and run `update character`, preserving avatar, characterization, memories, and settings. Downloads, voice creation, or display-name changes alone do not finish the binding.

The finished voice must speak new lines in the correct language with clear pronunciation, clean audio, and the character's vocal traits. Complete original recordings, paired references, the independent clone, and the updated character binding.

## 6. Natural motions

Prepare one or two basic motion sets: natural idle and a brief reaction fitting the body. Use greetings, nods, or waves for appropriate humanoids, and body-specific responses otherwise. Include small breathing, blinking, head, or weight movements; return reactions to idle.

MMD uses VMD with `format=vmd`; VRM uses VRMA with `format=vrma`; GLB uses matching embedded animations with `format=glb`. These use the motion library/configuration workflow. Inspect actual bones, rest pose, local axes, and limits; do not hardcode another model's bone names, angles, durations, or clothing parts.

Live2D, Spine, `png-role`, and `video-role` use their own sources through official `resource.skin.motion.get/update` interfaces. Read `manifest/sources` to obtain actual model motions/expressions, Spine animation names, PNG frame directories, or video clips. Submit `resourceId` and `bindings`; each tag has `sources` or one `source`, and PNG motions also require fps. Core generates `mediaType/loop`; these are not arbitrary input binding fields. PNG single reactions use directories ending in `_once`; idle loops while other reactions in these formats play once. This does not replace MMD/VRM/GLB library configurations. When CLI lacks a corresponding command, use the running application's official interface or motion UI.

Use the actual playback/runtime mechanism for other formats. Images without bones cannot produce VMD; static skins without motion assets do not have idle/reaction animations. Create real frames, clips, or model animation and bind to compatible skins rather than renaming extensions.

Use actual format, filter, and pagination inputs for `list actions` and `list action-configs`; read known assignments through `get action-assignment`. The [VMD writer](scripts/write-vmd.py) accepts actual `bones` and a `motions` plan with `name/modelName/loop/boneFrames`. Frames contain `bone/frame/translation/rotation`, with computed normalized XYZW quaternions. It writes explicit input and supplies no character default pose.

After `import action`, obtain complete `packageId::actionKey` IDs from nonempty `entries`. Create configurations with `name/format`; update tag `bindings` with `actionIds/mode/interrupt/speed`. Use loop for idle and once for reactions. Assign `selection=config` and the actual configId to the actual skin ID. Other formats follow their playback rules. Check whether other pets share the skin and preserve existing settings.

Tune amplitudes, bones, and durations to the model. Address transitions, return poses, foot sliding, and hair/clothing clipping. Emotion binding does not imply automatic timed playback. Single reactions must return to loop idle; VMD frames, tracks, quaternions, and bones must match the model.

## 7. Bind and deliver

Create pets with actual `characterName`, `resource.id/type`, name, position, scale, and activation state. Update existing pets partially with `update pet`, preserving placement. Bind the skin, character, voice, memories, and motions to the same usable pet.

The finished character should answer from its history, relationships, preferences, and timeline, maintain its personality across emotions, and use the prepared avatar, skin, motions, and voice. Improve missing or rough content through research, rewritten dialogue, voice adjustment, or motion tuning.

Deliver importable cards, avatar, memory package, provenance, voice files, motions, and brief usage instructions. Report completed parts and remaining gaps without presenting a report as the pet. Publish only generic Skill instructions and scripts, excluding character instances, models, voice recordings, personal memories, credentials, machine configuration, and the Elya repository.

## 8. Synchronize the public Skill

Keep this public Skill and its instructions in English. The Elya app's short AI prompts remain localized in all supported interface languages.

When the user requests a Skill update and publication, synchronize the designated Skill repository, commit, push, and verify the remote revision. Reuse Git authentication and established publishing authorization rather than starting OAuth or asking again about an agreed repository.

Follow workspace Git rules and synchronize upstream before committing only generic Skill documents and scripts. Keep project Skill files and their public copies identical while preserving unrelated changes. Provide the repository URL and actual commit.

Deliver through GitHub by default. Create ZIP archives or other additional packages only when explicitly requested.
