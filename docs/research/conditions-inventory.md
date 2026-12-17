# Conditions inventory: who games lock out, and how to let them in

> Research snapshot, December 2026. Both the corrections ("Catalog entries the research contradicts or corrects") and the proposed new IDs ("Gaps in the spec") have been applied to `spec/features.yaml` (spec 0.2.0) as `draft` features.
>
> Windows tools cited below (Magnifier, Live Captions, color filters, Narrator...) are examples from the research, not dependencies. Under [decision 0004](../decisions/0004-cross-platform.md), every feature must work on Windows, Linux (including Proton) and macOS, and external tools are documented with their equivalents on each system.
>
> Since [decision 0005](../decisions/0005-coop-in-scope.md), co-op games are in scope: features marked "out of scope" below because they exist only in multiplayer (chat speech-to-text and text-to-speech, ping systems, voice-chat captions) apply to co-op games. Competitive and anti-cheat games remain out of scope.

At least 60 distinct disabilities, conditions and situations can stop someone from playing a PC game. They fall into 14 categories. A small set of solution families covers most of them: text and subtitle presentation, input reshaping, time control, motion and flash comfort, and speech or audio output. The populations are large. WHO counts **1.3 billion people (16%) with a significant disability** ([WHO](https://who.int/health-topics/disability)), **at least 2.2 billion with a vision impairment** ([WHO](https://www.who.int/news-room/fact-sheets/detail/blindness-and-visual-impairment)) and **430 million with disabling hearing loss** ([WHO](https://www.who.int/news-room/fact-sheets/detail/deafness-and-hearing-loss)). Migraine alone affects 14-25% of adults ([Nature Reviews Neurology](https://www.nature.com/articles/s41582-022-00763-1.pdf); [PubMed 36693999](https://pubmed.ncbi.nlm.nih.gov/36693999/)). Situational use is larger still: **60% of Assassin's Creed Origins players (70% on PC) turned subtitles on** ([Ubisoft](https://news.ubisoft.com/en-us/article/324314/how-ubisoft-is-putting-the-spotlight-on-accessibility)), and **30% of Uncharted 4 players used one-handed controls**, against just under 1% of people who are one-handed (same source). For a modding project, the research shows a clear split. Input-shape fixes (remapping, toggles, turbo, macros, debounce, co-pilot), colour filters, magnification, mono audio, live captions and centre-dot overlays already work as **universal** external tools. Text scaling, screen-reader menus, game speed, pause and post-processing toggles are realistic at **engine level**, mainly in Unity through MelonLoader or BepInEx. Blind-playable gameplay, sound captions with direction, phobia asset swaps, skips, hints and objective reminders need **game-specific** work. The draft catalog in `spec/features.yaml` already covers the core well. This report proposes 44 new feature IDs plus several parameter extensions, flags 10 catalog entries the research corrects, and adds one caution.

## Three feasibility tiers and two evidence flags shape every entry

Each condition entry below gives four things. **Who** is affected, with sourced prevalence. **Barriers** are what blocks the player. **Solutions** are concrete examples from shipped games, mods, tools and guidelines, each with its catalog feature ID in backticks when one exists. **Modding** classifies each solution by the catalog's own `scope` values: *universal* (an external tool, no mod needed), *engine* (generic per engine, belongs in `core/`) or *game* (always game-specific work). Two flags mark weaker evidence. **(snippet)** means the claim came from a search-result summary and the page was not read in full. **(unverified)** means the figure circulates but no primary source was confirmed. Barrier lists for conditions without game-specific research (nystagmus, CVI, diplopia, hemianopia, most motor and chronic conditions, ADHD) are *inferred* from guideline impact categories, and are labelled as inferred.

Figures for "disabled gamers" vary by roughly an order of magnitude, depending on definitions nobody has published. Xbox cites **"more than 429 million players with some form of disability"** ([Xbox Wire, 2025](https://news.xbox.com/2025/07/09/accessible-games-initiative-tags-xbox-interview/)), after earlier figures of 425 million and 450 million ([Xbox Wire, 2024](https://news.xbox.com/en-us/2024/05/15/xbox-global-accessibility-awareness-day-2024/)). AbleGamers' **46 million US gamers** was presented at Devcom 2019 with no published method ([PocketGamer.biz](https://www.pocketgamer.biz/devcom-2019-26-of-the-us-has-a-disability-that-affects-them-playing-games)). A peer-reviewed 2026 paper puts disabled players at **about 20% of players** ([May et al., Frontiers 2026](https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2026.1823366/full)). Treat all of these as advocacy or vendor estimates, not epidemiology. No reliable gamer-specific prevalence was found for any single condition.

The guideline vocabulary used throughout comes from three sources. The Game Accessibility Guidelines (GAG) have six categories (Motor, Cognitive, Vision, Hearing, Speech, General) at three levels ([GAG](https://gameaccessibilityguidelines.com/full-list/)). The Xbox Accessibility Guidelines (XAG v3.2, 8 June 2023, now hosted on docs.xbox.com) number 101 to 123 ([docs.xbox.com](https://docs.xbox.com/build/game-principles/accessibility/xbox-accessibility-guidelines)). AbleGamers' APX patterns include "Slow It Down", "Bypass", "Save Early, Save Often", "Second Channel" and "Clear Text" ([accessible.games](https://accessible.games/accessible-player-experiences/access-patterns/)). The APX one-sheet says 22 patterns ([APX one-sheet](https://accessible.games/wp-content/uploads/2022/04/AbleGamers-APX-OneSheet.pdf)), but the public pattern page lists 21 names, so cite patterns by name, not by count.

One project rule changes what is in scope. The repository excludes multiplayer, anti-cheat and online-leaderboard games (repository `CLAUDE.md` and `docs/vision.md`). Chat speech-to-text and text-to-speech, ping systems and voice-chat captioning are therefore documented below but marked **out of scope**. So are the anti-cheat conflicts that ReShade and sound-radar overlays raise. Legally, the US DMCA §1201 accessibility exemption for PC games (2021) was reportedly not renewed in the following triennial ruling, because no one petitioned for it ([GamesRadar](https://www.gamesradar.com/games/the-same-us-copyright-office-decision-that-struck-down-a-major-game-preservation-effort-also-quietly-reversed-a-historic-dmca-win-for-accessibility-advocates)) (verify against Copyright Office documents). Mods therefore still depend on EULAs.

## Situational and temporary needs outnumber permanent ones

Microsoft's Persona Spectrum treats disability as a mismatch between a person and a design, and sorts it into permanent, temporary and situational columns. For upper limbs, its example is **26,000 people a year in the US losing an upper extremity, against more than 20 million** once arm injuries and situational one-handedness (a new parent holding a child) are counted ([Microsoft Inclusive Toolkit](https://download.microsoft.com/download/b/0/d/b0d4bf87-09ce-4417-8f28-d60703d672ed/inclusive_toolkit_manual_final.pdf); [Inclusive 101](https://inclusive.microsoft.design/articles/inclusive-101-guidebook)). Game telemetry tells the same story. Subtitle use far exceeds the deaf and hard-of-hearing population, and Sony reports that **7 of the 10 most-used accessibility options in The Last of Us Part II were subtitle-related** ([Sony Interactive](https://sonyinteractive.com/en/news/blog/naughty-dog-blazes-the-trail-for-accessible-storytelling/)). This is why the inventory gives temporary and situational limitations their own categories. It is also why every feature must toggle quickly and independently, which the project's vision already requires.

## The inventory, by category and condition

### Vision

#### Blindness
**Who.** Blindness is the severe end of the ≥2.2 billion people with vision impairment. Most affected people are over 50, and about 90% live in low- and middle-income countries ([WHO](https://www.who.int/news-room/fact-sheets/detail/blindness-and-visual-impairment)). There is no verified share of gamers. RNIB's 2026 summary reports that 84% of blind gamers say gaming improves their social interactions (snippet) ([RNIB/Activision](https://www.activision.com/cdn/research/RNIB-2026-IGD-Executive-summary.pdf)).
**Barriers.** Menus without narration are the first barrier. Street Fighter 6's World Tour mode is "entirely inaccessible" ([Can I Play That?](https://caniplaythat.com/2023/06/14/street-fighter-6-accessibility-review/)). Partial narration is common: Mortal Kombat 11 narrates the main menu but not options or move lists ([CIPT](https://caniplaythat.com/2019/06/29/blindality-mortal-kombat-11-blind-accessibility-review/)). Some readers cover menus only (Until Dawn remake, 2025) ([CIPT](https://caniplaythat.com/2025/07/25/until-dawn-remake-accessibility-review/)), and some games ship with none at all. A Ninja Gaiden 4 reviewer had to use Gemini to describe the screen ([Inviocean](https://inviocean.com/play/ninja-gaiden-4-blind-accessibility/)). Spatial navigation, aiming and visual-only HUD state such as meters and cooldowns are further barriers.
**Solutions.**
- Screen reader for menus and on-screen text (`vision.screen-reader-ui`). Diablo IV ships a built-in reader that also drives JAWS and NVDA ([Blizzard](https://news.blizzard.com/en-us/article/23954932/combatting-demons-with-accessibility-in-diablo-iv)). Dozens of community mods send text to screen readers through Tolk (NVDA, JAWS, SAPI fallback), for example Tangledeep ([repo](https://github.com/Destranis/tangledeep_access)), Outer Wilds ([repo](https://github.com/PlatinumTsuki/OuterWildsAccess)) and Roadwarden "Vigil" ([repo](https://github.com/EarthboundPromoter/Vigil)).
- Audio navigation (`vision.audio-navigation`). The Last of Us Part II's Enhanced Listen Mode is a sonar scan with an adjustable 10-30 m range ([PlayStation Blog](https://blog.playstation.com/2020/06/09/the-last-of-us-part-ii-accessibility-features-detailed/)). Diablo IV has map-pin sonar ([GINX](https://www.ginx.tv/en/diablo-4/accessibility-options)). Forza Motorsport's Blind Driving Assists took two years to build with blind consultant Brandon Cole ([Xbox Wire](https://news.xbox.com/en-us/2023/04/27/forza-motorsport-accessibility-features-blind-driving/)), and a blind tester won a race with them ([VGC](https://videogameschronicle.com/news/blind-player-tries-out-forza-motorsports-blind-drive-assist-feature-wins-a-race-using-it)). Scanners and pathfinding in Factorio Access ([mod portal](https://mods.factorio.com/mod/FactorioAccess)) and Stardew Access ([list](https://github.com/Molitvan/blind-accessible-games-list)) follow the same idea.
- Sound cues on interact prompts. God of War Ragnarök plays one for every prompt ([PlayStation Blog](https://blog.playstation.com/2022/05/19/god-of-war-ragnarok-accessibility-features-revealed/)) (gap: `vision.interact-cue`).
- Sonified gameplay state. Killer Instinct pans attack, receive and block cues in stereo ([XAG 103](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103)). Street Fighter 6 adds sounds for distance and attack height ([CIPT](https://caniplaythat.com/2023/06/14/street-fighter-6-accessibility-review/)) (gap: `vision.state-sonification`).
- Audio description of cutscenes, as in Mortal Kombat 1 ([ResetEra](https://www.resetera.com/threads/mortal-kombat-1-accessibility-features-a11y.763463/)) (gap: `vision.audio-description`).
- OCR read-aloud as a last resort (gap: `vision.ocr-speech`). NVDA's content recognition does this, and NV Access itself calls OCR "a last resort" ([NVDA guide](https://www.nvaccess.org/files/nvda/documentation/userGuide.html)). The Argus overlay (GI 2026) is a research prototype only ([poster](https://cs.uwaterloo.ca/~dvogel/gi2026/posters/1031c.pdf)).

**Modding.** *Universal:* OCR only, unreliable on stylised or moving text. *Engine:* a Tolk bridge plus UI focus hooks, reusable across Unity games through MelonLoader or BepInEx and [UnityAccessibilityLib](https://accessmods.github.io/). *Game:* text labelling, scanners, pathfinding, sonification and audio description.

#### Low vision (reduced acuity or contrast)
**Who.** Low vision is part of the 2.2 billion. Refractive error and cataract are the leading causes, concentrated in people over 50 ([WHO](https://www.who.int/news-room/fact-sheets/detail/blindness-and-visual-impairment)).
**Barriers.** Small or low-contrast text, thin UI lines, dark scenes and small targets. GAG Basic items name these directly: "Provide high contrast between text/UI and background" and "Use an easily readable default font size" ([GAG](https://gameaccessibilityguidelines.com/full-list/)).
**Solutions.**
- `vision.text-scale`, `vision.hud-scale` and `vision.hud-background`. Rayman Legends Retold offers a HUD backdrop at 50-100% opacity ([CIPT](https://caniplaythat.com/2026/09/29/ubisoft-tells-all-about-accessibility-in-rayman-legends-retold/)).
- `vision.high-contrast`. The Last of Us Part II mutes the environment and colours allies, enemies and items ([PlayStation](https://www.playstation.com/en-us/games/the-last-of-us-part-ii/accessibility/)). God of War Ragnarök adds backing opacity, background desaturation and 10 colour categories ([PlayStation Blog](https://blog.playstation.com/2022/05/19/god-of-war-ragnarok-accessibility-features-revealed/)).
- `vision.element-highlight`. A Hellblade mod highlights key elements (snippet) ([Nexus](https://www.nexusmods.com/hellbladesenuassacrifice/?tab=random)).
- A screen magnifier, as in The Last of Us Part II's touchpad zoom (gap: `vision.magnifier`).
- A choice of crosshair colour and design, a GAG Intermediate item (gap: `vision.crosshair-style`).
- God of War Ragnarök's one-click vision preset ([PlayStation](https://www.playstation.com/en-us/games/god-of-war-ragnarok/accessibility/)).

**Modding.** *Universal:* Windows Magnifier, with Ctrl+Alt+I to invert colours ([Microsoft](https://support.microsoft.com/en-us/help/4091364)), and crosshair overlays. *Engine:* text and UI scaling through Unity's Canvas Scaler and TextMeshPro, though per-game layout fixes are often needed. *Game:* high-contrast render modes, which need entity categories.

#### Colour vision deficiency (protan, deutan, tritan)
**Who.** About **1 in 12 men** ([NEI](https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/color-blindness)). Red-green deficiency affects about 8% of males and 0.5% of females of Northern European ancestry, and 4-6.5% of Chinese and Japanese men ([MDPI 2025](https://www.mdpi.com/2227-9032/13/16/2031); [PubMed 22472762](https://pubmed.ncbi.nlm.nih.gov/22472762/)). No breakdown by subtype was verified.
**Barriers.** Colour-coded teams, rarity tiers, minimaps and puzzles. GAG Basic says "Ensure no essential information is conveyed by a fixed colour alone" ([GAG](https://gameaccessibilityguidelines.com/full-list/)).
**Solutions.**
- `vision.colorblind-filter`. Forza Motorsport ships both "World Colorblindness Filters" and separate UI modes ([Xbox Wire](https://news.xbox.com/en-us/2023/04/27/forza-motorsport-accessibility-features-blind-driving/)). Off the shelf, there are ReShade Daltonize.fx ([ReShade forum](https://reshade.me/forum/shader-suggestions/1331-daltonize-shader)) and Windows colour filters (Win+Ctrl+C) ([Microsoft](https://support.microsoft.com/en-us/help/4091364)). Game mods exist too, such as Pizza Tower ([Nexus](https://www.nexusmods.com/pizzatower/mods/17)) and Factorio colorblind_ultimate ([portal](https://mods.factorio.com/mod/colorblind_ultimate/dependencies?direction=in)).
- In-game palette swaps for teams and outlines.
- Crosshair colour choice (gap: `vision.crosshair-style`).

Caveat: some "colourblind" ReShade shaders *simulate* deficiency rather than compensate for it ([Steam comment](https://steamcommunity.com/sharedfiles/filedetails/comments/3307246937)).
**Modding.** *Universal:* filters and daltonisation, which can distort art. *Game:* palette swaps, which need asset or shader access.

#### Achromatopsia (total colour blindness)
**Who.** Commonly cited as about 1 in 30,000 (unverified).
**Barriers.** Every piece of colour coding. Daltonisation does not help: a ReShade user with achromatopsia found protan, deutan and tritan modes useless ([ReShade forum](https://www.reshade.me/forum/suggestions/4222-achromatopsia-features)).
**Solutions.** A luminance-based monochrome shader (ReShade Monochrome, same source) or the Windows Grayscale filter. Also redundant shape or icon coding (GAG "fixed colour alone").
**Modding.** *Universal* for luminance tuning. Redundant coding is *game*-specific.

#### Central vision loss (age-related macular degeneration)
**Who.** **196 million people in 2020, projected to reach 288 million by 2040** ([Wong et al. 2014, PubMed 25104651](https://pubmed.ncbi.nlm.nih.gov/25104651/)).
**Barriers.** Reading text, and targets at the centre of the screen such as crosshairs (inferred from guidelines).
**Solutions.** `vision.text-scale`, magnification (gap: `vision.magnifier`), `vision.screen-reader-ui` with TTS output, audio cues, and `vision.element-highlight`.
**Modding.** Magnification and OCR are *universal*. Scaling and narration are *engine* level.

#### Peripheral field loss and hemianopia (tunnel vision, glaucoma, retinitis pigmentosa, post-stroke)
**Who.** No population prevalence was found, only clinical data on paediatric hemianopia ([PMC6300329](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6300329/)).
**Barriers.** Peripheral HUD and minimaps, and threats coming from off-screen. GAG asks to "Avoid placing essential temporary information outside the player's eye-line" and to make field of view adjustable ([GAG](https://gameaccessibilityguidelines.com/full-list/)).
**Solutions.** Moving HUD elements toward the centre (gap: `vision.hud-layout`, after GAG "Allow interfaces to be rearranged"). Adjustable field of view (`motion.fov`, which must allow narrowing as well as widening). Off-screen threat indicators (gap: `hearing.threat-indicators`). Full-screen magnification *hurts* this group because it shrinks the visible area (inferred).
**Modding.** FOV is often a config edit (*engine* or *game*). HUD layout is *game*-specific.

#### Nystagmus
**Who.** **24 per 10,000** in the general population (Leicestershire, 2009) ([PubMed 19458336](https://pubmed.ncbi.nlm.nih.gov/19458336/)). It appears in 33.3% of children in one cerebral visual impairment cohort ([IJO](https://www.ovid.com/jnls/ijo/fulltext/10.4103/ijo.ijo_801_22~cerebral-visual-impairment-in-children-multicentric-study)).
**Barriers (inferred).** Fast motion, small text and camera shake.
**Solutions.** `vision.text-scale`, `motion.camera-shake` and `motion.motion-blur`, plus turning off background motion (gap: `motion.background-motion`).
**Modding.** Mostly *engine* level: post-processing and scaling.

#### Cerebral or cortical visual impairment (CVI)
**Who.** Cerebral causes rose from 10.2% to 35.9% of childhood visual impairment in a Danish registry. Overall childhood visual impairment there is 1.6 per 1,000 ([Acta Ophthalmologica 2024](https://onlinelibrary.wiley.com/doi/full/10.1111/aos.16700)).
**Barriers (inferred).** Visual clutter, crowding and motion.
**Solutions.** `vision.high-contrast` with background desaturation (as in God of War Ragnarök) and `vision.element-highlight`. Also HUD decluttering (gap: `cognition.hud-declutter`) and turning off background motion (gap: `motion.background-motion`).
**Modding.** *Game* for highlighting. *Engine* or *game* for decluttering.

#### Double vision (diplopia) and convergence insufficiency
**Who.** Diplopia accounts for about **805,000 ambulatory visits and 50,000 emergency visits a year in the US** ([JAMA Ophthalmology](https://jamanetwork.com/journals/jamaophthalmology/fullarticle/2657477)). Convergence insufficiency affects 1.38% of adults (snippet) ([PMC4414695](https://pmc.ncbi.nlm.nih.gov/articles/PMC4414695)).
**Barriers (inferred).** Stereoscopic 3D, sustained close focus and fine alignment.
**Solutions.** `vision.element-highlight`, aim assist (gap: `motor.aim-assist`) and `vision.text-scale`.
**Modding.** *Game*-specific apart from text scaling. Evidence is thin.

#### Light sensitivity (photophobia)
**Who.** No prevalence found.
**Barriers (inferred).** Bright or white UI, bloom and flashes.
**Solutions.** Windows inverted colours and colour filters ([Microsoft](https://support.microsoft.com/en-us/help/4091364)). A brightness cap or dark UI (gap: `vision.brightness-limit`). `photosensitivity.flash-reduction`. Turning off bloom and lens effects (gap: `vision.post-effects`).
**Modding.** Partly *universal*: filters cannot remove in-game flashes. Post-processing is *engine* level.

### Hearing

#### Deaf (including sign-language users)
**Who.** **430 million people (over 5%)** need rehabilitation for disabling hearing loss, including 34 million children. The figure is projected to pass 700 million by 2050 ([WHO](https://www.who.int/news-room/fact-sheets/detail/deafness-and-hearing-loss)). The often-quoted 70 million sign-language users is unverified. In a self-selected survey of 230 disabled players, 8 were Deaf (about 3.5%) ([arXiv 1805.11352](https://arxiv.org/pdf/1805.11352)).
**Barriers.** Unsubtitled speech. Audio-only cues such as enemy gunshots ([XAG 103](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/103)). Core mechanics that depend on hearing, such as hunting in Red Dead Redemption 2 ([CIPT](https://caniplaythat.com/2019/02/19/deaf-game-review-red-dead-redemption-2/)). Subtitles that cannot be turned on before the intro plays ([XAG 104](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/104)).
**Solutions.**
- `hearing.subtitles`. Gears 5 turns them on by default at first launch.
- `hearing.subtitles-style`. XAG 104 sets the acceptance criteria: scalable to at least 200%, at most 40 characters per line, at most two lines, 0-100% background opacity, speaker names and directional arrows ([XAG 104](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/104)).
- `hearing.captions`. Minecraft shows "<" and ">" direction markers, and Far Cry New Dawn captions a snake's noise (same source).
- `hearing.sound-visualizer`, as in Fortnite ([GameSpot](https://www.gamespot.com/articles/how-to-use-visualize-audio-effects-in-fortnite/1100-6498314/)).
- The Last of Us Part II's awareness indicators ([PlayStation](https://www.playstation.com/en-us/games/the-last-of-us-part-ii/accessibility/)) (gap: `hearing.threat-indicators`).
- Combat vibration cues (same source) (gap: `hearing.haptic-cues`).
- Forza Horizon 5's ASL and BSL interpreter overlay ([XAG 104](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/104)) (gap: `hearing.sign-language`).

**Modding.** *Universal:* Windows 11 Live Captions caption speech on-device, but without speaker names or direction ([Microsoft](https://support.microsoft.com/windows/use-live-captions-to-better-understand-audio-b52da59c-14b8-4031-aeeb-f6a47e6055df)) (gap: `hearing.live-captions`). *Engine:* captions for sound effects, with direction taken from the emitter position, by hooking Unity AudioSource or FMOD/Wwise events. This is plausible, but no generic implementation was found. *Game:* speaker names, sign language and awareness indicators.

#### Hard of hearing, hearing-aid and cochlear-implant users
**Who.** **15% of US adults (37.5 million)** report some trouble hearing. Of the 28.8 million who could benefit from hearing aids, only 16% of adults aged 20-69 have ever used them. More than 1 million cochlear implants have been placed worldwide ([NIDCD](https://www.nidcd.nih.gov/health/statistics/quick-statistics-hearing)). In the gamer survey above, 28 of 230 were hard of hearing (about 12%) ([arXiv](https://arxiv.org/pdf/1805.11352)).
**Barriers.** Music and effects mask speech ([XAG 105](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/105)). Loss of spatial cues and of speech in noise is inferred for implant users; there is no game study.
**Solutions.**
- `hearing.volume-channels`. Grounded has six sliders (XAG 105).
- `hearing.mono-audio`.
- `hearing.subtitles-style`.
- Ducking background sound during speech, from GAG "Keep background noise to minimum during speech" ([GAG](https://gameaccessibilityguidelines.com/full-list/)) (gap: `hearing.dialogue-priority`).

**Modding.** Per-app volume is *universal*. Per-channel mixing is *engine* or *game* level.

#### Single-sided deafness and unilateral hearing loss
**Who.** **7.2% of US adults**, and only about 2% of them use a hearing aid ([Golub et al. 2018](https://zendy.io/title/10.1002/lary.27017)).
**Barriers.** Audio panned to the deaf side is missed (XAG 105). One-ear-deaf Apex players have reported this problem ([EA Answers](https://answers.ea.com/t5/General-Discussion/One-ear-Deaf-gamer/td-p/7531603)).
**Solutions.** `hearing.mono-audio`. Diablo III offers mono output, and God of War Ragnarök detects the system mono setting automatically ([PlayStation](https://www.playstation.com/en-us/games/god-of-war-ragnarok/accessibility/)). Because mono discards direction, a visual replacement is needed: `hearing.captions` with direction, or `hearing.sound-visualizer` (XAG 104).
**Modding.** *Universal:* the Windows mono toggle ([Microsoft](https://support.microsoft.com/accessibility/windows/make-windows-easier-to-hear)). Visual direction is *engine* or *game* level.

#### Tinnitus
**Who.** **About 14.4% of adults worldwide** have experienced tinnitus, and about 2% have it severely ([NIDCD](https://www.nidcd.nih.gov/health/statistics/quick-statistics-hearing)). More than 1 billion young people are at risk of hearing loss from unsafe listening ([WHO](https://www.who.int/news-room/fact-sheets/detail/deafness-and-hearing-loss)).
**Barriers (inferred, no game study).** Sudden loud effects and high-frequency UI sounds.
**Solutions.** `hearing.volume-channels`. A loudness limiter (gap: `hearing.loudness-limit`; no game example was sourced). Visual substitutes so players can keep the volume low; The Last of Us Part II addresses players who need little or no sound ([PlayStation](https://www.playstation.com/en-us/games/the-last-of-us-part-ii/accessibility/)).
**Modding.** Limiting is *universal* in theory, through an OS audio processing object (unverified).

#### Hyperacusis and noise sensitivity
**Who.** **0.2-17.2%** of the general population, higher in women ([Ren et al. 2021](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8446270/)). A figure of about 27% among autistic people circulates (snippet, unverified).
**Barriers and solutions.** As for tinnitus, plus startle. Add startle reduction (gap: `phobia.startle-reduction`).

#### Auditory processing disorder
**Who.** 1.94 per 1,000 school-age children, which the authors call an underestimate ([PubMed 27718346](https://pubmed.ncbi.nlm.nih.gov/27718346)). A 2-7% estimate appears only on Wikipedia (low reliability).
**Barriers.** Speech competing with background sound, and missed audio events (XAG 105).
**Solutions.** `hearing.subtitles`, dialogue priority (gap), and `cognition.pause-anywhere` for cinematics. Gears 5 pauses video sequences on a button press (XAG 105).
**Modding.** Live captions are *universal*. Mix changes are *engine* level.

#### Deafblindness
**Who.** About **0.2% of people have severe deafblindness and about 2% a milder form** ([WFDB 2018](https://wfdb.eu/wp-content/uploads/2019/04/WFDB-global-report-2018.pdf)). Among children, 0.05% have severe and 0.14% moderate deafblindness ([WFDB 2023](https://www.senseinternational.org.uk/wp-content/uploads/2023/09/ENG_WFDB-2nd-Global-Report_-FINAL-V6.pdf)).
**Barriers.** Visual substitutes for audio fail when vision is also impaired (inferred). Haptics cannot be assumed: some setups have none ([XAG 103](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/103)).
**Solutions.** Designed haptic cues (gap: `hearing.haptic-cues`). Audio-to-haptics hardware such as Razer Sensa, which is marketed for immersion and has not been evaluated for deafblind players ([Razer](https://razer.com/technology/razer-sensa)). Screen-reader output, which can reach braille displays (inferred), and very large captions.
**Modding.** Audio-to-haptics is *universal*. Designed cues are *game*-specific. No research on deafblind gamers was found.

### Speech

#### Stuttering and speech disfluency
**Who.** **About 1% or less of adults** stutter. **7.2% of US children aged 3-17** had a voice, speech or language disorder in the past year ([NIDCD](https://www.nidcd.nih.gov/health/statistics/quick-statistics-voice-speech-language)).
**Barriers.** Required voice input. GAG Basic says speech input must be only "supplementary / alternative" ([GAG](https://gameaccessibilityguidelines.com/full-list/)). Voice chat ([XAG 119](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/119)). Mockery of speech impediments in RPG writing ([Game Studies](https://gamestudies.org/2302/articles/burrellkim)). Children who stutter play chat-based online games as much as their peers, but use more one-word expressions ([Kara et al. 2024](https://www.ebsco.com/articles/communication-and-mass-media/79d3c289-f4e7-56f4-913d-cfdd19779730/comparison-of-participation-in-online-games-and-communication-experiences-of-school-age-children-who-do-and-do-not-stutter-exploratory-study)).
**Solutions.** A button alternative for every voice command (gap: `motor.speech-input-alternative`). Speech recognition based on a small vocabulary or on a volume threshold instead of words (GAG Intermediate and Advanced). Chat speech-to-text and text-to-speech, and ping systems (out of scope).
**Modding.** Remapping a single-player voice command to a button is *game* or *engine* work.

#### No or limited speech (mutism, dysarthria, non-verbal and AAC users)
**Who.** No reliable prevalence for dysarthria, mutism or AAC use was found. An archived NIDCD figure gives about 7.5 million people in the US with voice trouble, pre-2008 ([NIDCD archive](https://webarchive.library.unt.edu/eot2008/20080916055732/http://www.nidcd.nih.gov/health/statistics/vsl.asp)).
**Barriers.** As for stuttering. Voice as an input method raises specific problems for people with disfluent speech ([Swansea](https://cronfa.swansea.ac.uk/Record/cronfa60384/Download/60384__24542__0b1426fe870d48a292915994d9139f2a.pdf)).
**Solutions (multiplayer, out of scope).** Text-to-speech chat as in Sea of Thieves and Gears 5 (XAG 119). The Apex Legends ping system, whose patent EA made free in 2021 ([GamesRadar](https://www.gamesradar.com/ea-secures-a-patent-for-the-apex-legends-ping-system-and-its-giving-it-away-for-free)). Xbox party-chat synthesis ([Xbox Wire](https://news.xbox.com/en-us/2021/05/12/introducing-party-chat-speech-transcription-and-synthesis/)). In single-player scope, only `motor.speech-input-alternative` applies.

### Motor and physical

XAG 107 frames motor barriers along three axes that **remapping alone does not fix**: *speed* (rapid presses, reflexes), *complexity* (simultaneous inputs or combos) and *duration* (holds of 2-3 seconds or more, sustained trigger pressure). It adds mouse-only or analogue-only requirements, path gestures, activation on the press rather than the release, and required stick clicks ([XAG 107](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/107)). The barrier profiles per condition below map conditions onto XAG 107's impact categories. That mapping is inferred.

#### Limited reach, strength or range of motion (general mobility)
**Who.** Mobility is the most common disability type in the US, at **12.1% of adults** ([CDC](https://www.cdc.gov/disability-and-health/articles-documents/disability-impacts-all-of-us-infographic.html)).
**Barriers.** Reaching distant keys, requirements for two sticks, simultaneous inputs.
**Solutions.**
- `motor.remap`, action-to-any-input, including Esc on PC (XAG 107).
- Simplified control schemes such as Street Fighter 6 Modern, which professionals also consider competitive ([Dexerto](https://www.dexerto.com/street-fighter/how-to-use-modern-controls-street-fighter-6-2157503/)) (gap: `motor.simplified-controls`).
- A macro system, from GAG "Provide a macro system" (gap: `motor.macro`).
- `motor.hold-to-toggle` and aim assist (gap: `motor.aim-assist`).

**Modding.** *Universal:* Steam Input, reWASD and similar mappers ([Steamworks](https://partner.steamgames.com/doc/features/steam_controller/getting_started_for_players?l=english)). Simplified schemes and aim assist are *game*-specific.

#### One-handed play and limb difference or amputation
**Who.** Just under 1% of people are one-handed ([Ubisoft/Ian Hamilton](https://news.ubisoft.com/en-us/article/324314/how-ubisoft-is-putting-the-spotlight-on-accessibility)). In the US, 26,000 people a year lose an upper extremity ([Microsoft](https://download.microsoft.com/download/b/0/d/b0d4bf87-09ce-4417-8f28-d60703d672ed/inclusive_toolkit_manual_final.pdf)).
**Barriers.** Two-handed keyboard-and-mouse or two-stick layouts, chords and stick clicks. Prosthetics lack fine pressure control (XAG 107).
**Solutions.**
- `motor.remap` with one-handed presets, like The Last of Us Part II's "Right Hand Only" and "Left Hand Only" ([PlayStation](https://www.playstation.com/en-us/games/the-last-of-us-part-ii/accessibility/)).
- Arrow-key look as an alternative to the mouse, as in Grounded (XAG 107) (gap: `motor.digital-only`).
- Macros, and co-pilot (gap: `motor.copilot`).

**Modding.** Presets and macros are *universal*. Arrow-key camera control is *game*-specific unless the game already reads keys.

#### Spinal cord injury (paraplegia, tetraplegia)
**Who.** **15.4 million people in 2021** ([WHO](https://www.who.int/news-room/fact-sheets/detail/spinal-cord-injury)). Prevalence rose 81.5% between 1990 and 2019 ([Lancet Neurology](https://www.thelancet.com/journals/laneur/article/PIIS1474-4422(23)00287-9/fulltext)).
**Barriers.** Tetraplegia means relying on mouth, head, eye or voice input, which brings speed and timing barriers (XAG "AT input users"). Paraplegia mostly raises setup and posture issues (inferred).
**Solutions.**
- QuadStick, a sip-and-puff mouth controller ([LifeZest](https://lifezest.co/adaptive-gaming-controllers/)).
- Tobii Eye Tracker 5 ([United Spinal](https://unitedspinal.org/pdf/Accessible_Gaming_Guide.pdf)).
- The Xbox Adaptive Controller with switches ([Xbox](https://www.xbox.com/en-us/accessories/controllers/xbox-adaptive-controller)).
- Talon voice and noise control ([Talon](https://talonvoice.com/?fileGuid=sFMARu7MFl4RkDcW)). One user reports VoiceAttack latency of 1.2-1.5 s, too slow for real-time play (anecdotal) ([forum](https://discourse.zone/t/accessibility-hacks-adventures-in-hands-free-gaming/25840)).
- `assist.game-speed`, and GAG Advanced "very simple control schemes that are compatible with assistive technology devices, such as switch or eye tracking".

**Modding.** Assistive-technology mapping is *universal*. Game speed is *engine* level.

#### Essential tremor and Parkinson's disease
**Who.** Essential tremor affects **about 1.33%** of people, rising to **about 5.79% at age 65 and over** ([Tremor journal 2024](https://tremorjournal.org/articles/10.5334/tohm.632)). Parkinson's affects more than 1% of people aged 60 and over ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12028286/)).
**Barriers.** Fine aiming, small click targets and activation on the press. Mouse-only PC games, which XAG names explicitly for tremor (XAG 107). Parkinson's adds slowness and freezing, which turn into timing barriers (inferred).
**Solutions.**
- An input filter (gap: `motor.input-filter`): GAG Advanced's "cool-down period (post acceptance delay) of 0.5 seconds", and XAG's activation on release. Microsoft Solitaire lets players cancel by moving off the target (XAG 107).
- Sensitivity adjustable by at least ±50% (gap: `motor.sensitivity`).
- Lock-on and auto-target, as in The Last of Us Part II (gap: `motor.aim-assist`).
- `assist.game-speed` and `motor.timing-window`.

**Modding.** Filters and sensitivity curves are *universal*. Aim assist is *game*-specific.

#### Progressive neuromuscular conditions (ALS/MND, muscular dystrophy, SMA)
**Who.** No sourced prevalence (see Known gaps).
**Barriers (inferred).** Needs change over time. Very low strength makes trigger force and holds hard. Fatigue. Many people eventually use eye tracking or switches.
**Solutions.** Saved profiles that can be adjusted over time, `motor.hold-to-toggle`, `assist.game-speed`, eye tracking, co-pilot (gap: `motor.copilot`, Xbox Controller Assist ([Xbox](https://www.xbox.com/en-IE/community/for-everyone/accessibility))), `assist.damage` and `assist.skip-section`.
**Modding.** The input layer is *universal*. Assists are *game*-specific.

#### Cerebral palsy
**Who.** The CDC figure of 1 in 345 children is unverified.
**Barriers (inferred).** Involuntary movements cause accidental presses, and precise timing and holds are hard.
**Solutions.** Input filter (gap), `motor.timing-window`, `assist.game-speed` and switch-compatible schemes.
**Modding.** *Universal* filters. *Engine*-level speed.

#### Multiple sclerosis
**Who.** **2.8 million people in 2020** ([MSIF Atlas](https://www.msif.org/wp-content/uploads/2020/10/Atlas-3rd-Edition-Epidemiology-report-EN-updated-30-9-20.pdf)) and about 3.1 million in the 2024 update ([MS News Today](https://multiplesclerosisnewstoday.com/news-posts/2026/10/01/3-million-people-living-ms-globally-report-shows/)).
**Barriers (inferred).** Fatigue, intermittent tremor and weakness, and session length.
**Solutions.** `cognition.pause-anywhere`, save anywhere (gap: `assist.save-anywhere`), `motor.hold-to-toggle` and `assist.game-speed`.

#### Arthritis (osteoarthritis, rheumatoid arthritis)
**Who.** Osteoarthritis affected **about 528 million people in 2019** ([WHO](https://www.who.int/news-room/fact-sheets/detail/osteoarthritis)). No rheumatoid arthritis figure was sourced.
**Barriers (inferred).** Pain on grip, holds and repeated presses.
**Solutions.**
- `motor.hold-to-toggle`. The Last of Us Part II lets each hold be set to toggle.
- `motor.mash-to-hold`. The Last of Us Part II offers "Repeated button press: Hold" ([PlayStation](https://www.playstation.com/en-us/games/the-last-of-us-part-ii/accessibility/)).
- `motor.auto-fire` and `motor.auto-action`, such as God of War Ragnarök's auto-sprint ([PlayStation](https://www.playstation.com/en-us/games/god-of-war-ragnarok/accessibility/)).

**Modding.** Toggles and turbo are *universal*.

#### Repetitive strain injury and carpal tunnel syndrome
**Who.** No prevalence was sourced.
**Barriers.** Repetition and holds. The Long Dark converts every press-and-hold into a press "for people with CTS" (XAG 107).
**Solutions and modding.** As for arthritis.

### Chronic illness and fatigue

#### Chronic pain and fibromyalgia
**Who.** **1.71 billion people** have musculoskeletal conditions, and low back pain is the leading cause of disability in 160 countries ([WHO, via mirror](https://mca.essensys.ro/news-room/fact-sheets/detail/musculoskeletal-conditions)). Fibromyalgia affects about 2% of US adults ([NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/books/NBK607384/)).
**Barriers.** Duration, repetition and grip strain. These match XAG's "chronic pain" impact category ([XAG 107](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/107)).
**Solutions.** `motor.hold-to-toggle`, `motor.mash-to-hold`, `motor.auto-action` and `cognition.pause-anywhere`.
**Modding.** The input layer is *universal*.

#### ME/CFS and long COVID
**Who.** ME/CFS affects **1.3% of US adults (about 3.3 million)**, in a self-reported CDC survey from 2021-2022 ([Psychiatrist.com](https://www.psychiatrist.com/news/new-cdc-report-reveals-higher-than-expected-chronic-fatigue-cases/)). Long COVID estimates conflict, at 6% versus 17.9% of US adults (unverified) ([PNAS 2025](https://www.pnas.org/doi/10.1073/pnas.2426874122)).
**Barriers.** Session length, no pause or save, long unskippable sequences and sustained holds (XAG "players who fatigue easily"). Cognitive fog is inferred.
**Solutions.**
- `cognition.pause-anywhere` and save anywhere (gap: `assist.save-anywhere`; AGI tag "Save Anytime" ([docs.xbox.com](https://docs.xbox.com/build/game-principles/accessibility/accessibility-feature-tags))).
- `assist.skip-section` and `assist.damage`. Rayman Legends Retold's Fairy Blessing grants invulnerability, flight and self-revival ([Noisy Pixel](https://noisypixel.net/rayman-legends-retold-accessibility-fairy-blessing-arachnophobia-mode/)).
- `cognition.objective-reminder`.

**Modding.** Pause is *engine* level. Saves and skips are *game*-specific.

#### Postural orthostatic tachycardia syndrome (POTS)
**Who.** No figure for the general population. POTS was comorbid in 51.9% of ME/CFS and 48.7% of long COVID patients in one dataset ([PNAS 2025](https://www.pnas.org/doi/10.1073/pnas.2426874122)).
**Barriers and solutions (inferred).** A need to stop at any moment, so `cognition.pause-anywhere` and `assist.save-anywhere`.

#### Joint hypermobility and Ehlers-Danlos syndromes
**Who.** Joint hypermobility affects 10-20% of the general population, and up to 57% of POTS patients ([PMC11410636](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11410636/)). hEDS is likely underdiagnosed.
**Barriers (inferred).** Sustained grip risks subluxation.
**Solutions.** Removing holds, remapping to comfortable inputs, and adaptive hardware.

### Cognitive and neurodivergent

The evidence base here is thin. A 2026 systematic review found **only 48 empirical studies from 2014-2025**. Two-thirds were serious games, 91.67% did not define accessibility, and only 3 involved neurodivergent people as co-designers. The review names five recurring barriers: "excessive cognitive load and complex navigation", "time pressure and unmodifiable difficulty", "sensory overload", "limited customisation beyond colour or contrast" and inaccessible multiplayer ([Sousa et al., MDPI 2026](https://www.mdpi.com/2673-7272/6/1/18)). W3C COGA turns these into design objectives, such as "Ensure Processes Do Not Rely on Memory" and "Avoid Data Loss and 'Timeouts'" ([W3C COGA](https://www.w3.org/TR/coga-usable/)). Commercial-game features in this category are *industry precedent*, not proven efficacy.

#### ADHD
**Who.** **2.58% of adults** have persistent ADHD and **6.76%** symptomatic ADHD ([Song et al. 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC7916320)). An umbrella review gives 3.10% ([PMC11859750](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11859750/)).
**Barriers (inferred from COGA "Help Users Focus").** Long unskippable sequences, long stretches without saves, crowded HUDs.
**Solutions.** `cognition.pause-anywhere`, `cognition.objective-reminder`, HUD decluttering (gap: `cognition.hud-declutter`), `assist.save-anywhere` (gap) and `cognition.dialogue-pacing`.

#### Autism
**Who.** **About 1 in 127 people worldwide**, nearly 62 million ([WHO](https://www.who.int/news-room/fact-sheets/detail/autism-spectrum-disorders)). In the US, 1 in 31 eight-year-olds, from 16 sites that are not nationally representative ([CBS News](https://www.cbsnews.com/news/autism-rate-cdc-study-2025)).
**Barriers.** Sensory overload, unpredictability and implicit rules ([Sousa et al.](https://www.mdpi.com/2673-7272/6/1/18)). XAG 118 notes that flashing images affect autistic players ([XAG 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118)).
**Solutions.** `hearing.volume-channels`, `photosensitivity.flash-reduction`, startle reduction (gap), content warnings (gap: `phobia.content-warnings`), background motion off (gap), and a controls reminder (gap: `cognition.controls-reminder`).

#### Intellectual disability and Down syndrome
**Who.** The global figure of about 1% for intellectual disability is unverified. Down syndrome occurs in **1 in 640 US births** ([CDC](https://www.cdc.gov/birth-defects/living-with-down-syndrome)).
**Barriers.** Complex navigation, cognitive load, and difficulty that cannot be changed ([Sousa et al.](https://www.mdpi.com/2673-7272/6/1/18)).
**Solutions.**
- `assist.damage` and `assist.skip-section`.
- Navigation assist (gap: `assist.navigation-assist`). The Last of Us Part II points toward the objective with one input ([PlayStation Blog](https://blog.playstation.com/2020/06/09/the-last-of-us-part-ii-accessibility-features-detailed/)).
- Graduated puzzle hints (gap: `cognition.puzzle-hints`).
- Offering an assist after repeated failure (gap: `assist.offer-after-failure`).

#### Dementia and age-related cognitive decline
**Who.** **57 million people in 2021**, with about 10 million new cases a year ([WHO](https://www.who.int/news-room/fact-sheets/detail/dementia)). Young-onset dementia rose from 3.68 million in 1990 to 7.76 million in 2021 ([eClinicalMedicine](https://www.thelancet.com/journals/eclinm/article/PIIS2589-5370(24)00447-4/fulltext)).
**Barriers.** Reliance on memory, losing track after a break, data loss and timeouts ([COGA](https://www.w3.org/TR/coga-usable/)).
**Solutions.** `cognition.objective-reminder`. A story recap (gap: `cognition.story-recap`, from GAG "If using a long overarching narrative, provide summaries of progress"). A controls reminder (gap). Save thumbnails (GAG).

#### Acquired brain injury: stroke and traumatic brain injury
**Who.** **93.8 million stroke survivors** and 11.9 million new strokes a year ([GBD 2021](https://openaccess.city.ac.uk/id/eprint/33823/1/GBD%202021%20Stroke%20and%20risk%20factors%20.pdf)). More than **69 million TBIs a year**, a figure found through secondary citations ([PMC8238020](https://pmc.ncbi.nlm.nih.gov/articles/PMC8238020/)).
**Barriers (inferred).** Fatigue, slowed processing, light and sound sensitivity, and memory problems. Hemiparesis brings in the one-handed barriers, and aphasia the reading barriers.
**Solutions.** `assist.game-speed`, `cognition.pause-anywhere`, one-handed presets (`motor.remap`), `photosensitivity.flash-reduction`, the motion features, and `vision.screen-reader-ui` with TTS output.

#### Memory, executive-function and processing-speed difficulties (cross-diagnostic)
**Who.** No standalone prevalence exists; COGA treats these as functions shared across diagnoses ([COGA](https://www.w3.org/TR/coga-usable/)).
**Barriers.** Memorised controls and calculations, timed text and timeouts.
**Solutions.**
- `cognition.objective-reminder`, controls reminder (gap) and `cognition.dialogue-pacing`.
- `motor.timing-window` and `motor.qte-assist`.
- `assist.game-speed`. Marvel's Spider-Man 2 offers 70%, 50% and 30% on a shortcut ([PlayStation Blog](https://blog.playstation.com/2023/09/28/marvels-spider-man-2-builds-on-accessibility-in-previous-titles-and-introduces-new-features/)), and Celeste offers 50-90% ([Wikipedia](https://en.wikipedia.org/wiki/Celeste_(video_game))).

**Modding.** Unity `Time.timeScale` is one global value ([Unity docs](https://docs.unity.com/en-us/engine/6000.3/script-reference/unityengine/time/timescale)). BepInEx speed mods already exist for many games, for example DspGameSpeed ([Thunderstore](https://thunderstore.io/c/dyson-sphere-program/p/dsp-mods/DspGameSpeed)), so speed control is *engine* level.

#### Dyscalculia
**Who.** **3.6-6.5%** ([Butterworth](https://siegler.tc.columbia.edu/wp-content/uploads/2026/03/butterworth.pdf)) or 3-6% ([Shalev](https://mathcognitionucsf.github.io/dyscalculia/shalev_prevalence.pdf)). The popular "6%" has no traceable source.
**Barriers.** Stats, damage maths, percentages and currencies ([COGA](https://www.w3.org/TR/coga-usable/)).
**Solutions.** Bars, icons or comparisons instead of raw numbers (gap: `cognition.number-alternatives`, after COGA "Provide Alternatives for Numerical Concepts").
**Modding.** *Game*-specific.

#### Developmental coordination disorder (dyspraxia)
**Who.** **5% of children** in a 2024 meta-analysis, or about 2% under stricter criteria (snippet) ([PMC11464289](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11464289/)).
**Barriers (inferred).** Combos, precise timing and QTEs.
**Solutions.** Simplified controls and macros (gaps), `motor.qte-assist`, `motor.timing-window` and `assist.game-speed`.

### Reading, literacy and language

#### Dyslexia
**Who.** **5-17.5% of primary-school children** ([PMC8870220](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8870220/)).
**Barriers.** Dense, small or timed text, and auto-advancing dialogue.
**Solutions.**
- `vision.readable-font`. Rayman Legends Retold offers an alternative sans-serif font ([Final Weapon](https://finalweapon.net/2026/09/22/rayman-legends-retold-reveals-game-overview-trailer-and-accessibility-features/)).
- `vision.text-scale` and `cognition.dialogue-pacing`.
- `vision.screen-reader-ui` with TTS output.
- Spacing that follows the BDA style guide: 12-14 pt text, letter spacing about 35% of the average letter width, word spacing at least 3.5 times the letter spacing, line spacing 1.5 ([BDA 2023](https://cdn.bdadyslexia.org.uk/uploads/documents/Advice/style-guide/BDA-Style-Guide-2023.pdf?v=1680514568)) (gap: spacing parameters). No study comparing dyslexia fonts with plain sans-serif was read.

**Modding.** Font and spacing replacement is *engine* level.

#### Low literacy
**Who.** **739 million adults were illiterate in 2024**, two-thirds of them women ([UNESCO](https://www.unesco.org/sites/default/files/medias/fichiers/2025/09/ild-2025-factsheet.pdf)). In PIAAC countries, 18% of adults lack the most basic proficiency (snippet, same source).
**Barriers.** Text-only instructions.
**Solutions.** Voiced text: GAG Advanced asks to "Provide pre-recorded voiceovers for all text", and TTS can fill in (`vision.screen-reader-ui`). Icons, from COGA "Use Icons that Help the User". Plain language, from GAG "Use simple clear language". OCR read-aloud (gap: `vision.ocr-speech`). No PC tool dedicated to reading game text aloud was found, which makes this an open niche.

#### Non-native language and untranslated games
**Who.** No figure found.
**Barriers.** Untranslated text, and timed text read in a second language.
**Solutions.** OCR translation overlays such as Translumo ([GitHub](https://github.com/vzb3nf7u/translumo)) and RSTGameTranslation ([GitHub](https://github.com/thanhkeke97/RSTGameTranslation)). LunaTranslator's process-hook mode is more accurate than OCR but depends on the engine ([issue](https://github.com/HIllya51/LunaTranslator/issues/2575)) (gap: `cognition.text-translation`). Also `cognition.dialogue-pacing`.
**Modding.** OCR is *universal*. Text hooks are *engine* level.

### Mental health and phobias

#### Anxiety disorders
**Who.** **470 million people**, including 146 million children and adolescents (2023 data) ([WHO](https://www.who.int/news-room/fact-sheets/detail/mental-disorders)).
**Barriers.** Sudden events, time pressure and punishing failure. GAG frames these as cognitive and motor barriers. No research linking them to anxiety in games was found.
**Solutions.** Startle reduction (gap, from GAG Advanced "Avoid any sudden unexpected movement or events"). Content warnings (gap). Changing difficulty during play and practising without failure (GAG). `assist.damage`. XAG 123 "Mental health best practices" exists, but its content was not fetched.

#### PTSD and trauma
**Who.** **3.6% of US adults in a given year** (5.2% of women, 1.8% of men) ([NIMH](https://www.nimh.nih.gov/health/statistics/post-traumatic-stress-disorder-ptsd)). This is National Comorbidity Survey data from 2001-2004.
**Barriers.** Triggering content, gore and sudden loud sounds.
**Solutions.** `phobia.content-filter` (blood). GAG "Provide an option to disable blood and gore". Content warnings: Does the Dog Die crowd-sources trigger votes per game ([DTDD](https://doesthedogdie.com/media/15941)). Loudness limiting (gap).
**Modding.** Warnings are *universal* (an external database). Gore filters are *game*-specific.

#### Depression, OCD, eating disorders, bipolar disorder, schizophrenia
**Who.** Depression affects 322 million people, bipolar disorder 36 million, schizophrenia about 27 million and eating disorders 18 million ([WHO](https://www.who.int/news-room/fact-sheets/detail/mental-disorders)). OCD affects 1.2% of US adults in a given year ([NIMH](https://www.nimh.nih.gov/health/statistics/obsessive-compulsive-disorder-ocd)).
**Barriers.** No game-specific documentation was found. Triggers are tracked only on community content-warning sites.
**Solutions.** Content warnings (gap), difficulty and assists. Evidence is weak.

#### Specific phobias: arachnophobia
**Who.** Specific phobia affects **9.1% of US adults in a given year** (12.5% over a lifetime; 19.3% of adolescents over a lifetime) ([NIMH](https://www.nimh.nih.gov/health/statistics/specific-phobia)). There is no breakdown by phobia.
**Barriers.** Spiders are a common enemy type ([VICE](https://vice.com/en/article/spiders-are-a-popular-video-game-monster-theyre-also-an-accessibility-problem)).
**Solutions (`phobia.content-filter`).**
- Grounded (2020) makes spiders progressively less spider-like ([GameSpot](https://gamespot.com/articles/grounded-lets-you-make-the-spiders-less-terrifying/1100-6480035/)).
- Hogwarts Legacy added a mode in May 2023 that swaps spider models and also reduces spider sounds. A fan mod did the same first, in February 2023 ([PC Gamer](https://www.pcgamer.com/hogwarts-legacy-arachnophobia-mode); [Game*Spark](https://www.gamespark.jp/article/2023/02/11/126990.html)).
- Satisfactory replaces spiders with a flat cat image, which VICE called "a hack" ([wiki](https://satisfactory.wiki.gg/wiki/Arachnophobia_mode)).
- Rayman Legends Retold removes background spiders entirely ([Ubisoft News](https://news.ubisoft.com/en-us/article/1EDh3olZPQOlu31obBGdP1/rayman-legends-retold-accessibility-spotlight)).
- Skyrim mods turn spiders into bears ([Nexus 26468](https://www.nexusmods.com/skyrim/mods/26468)).

**Modding.** *Game*-specific asset swaps. The best versions also change the related sounds.

#### Specific phobias: thalassophobia and other phobias
**Who.** Covered by the specific-phobia figure above.
**Barriers.** Deep, dark water with low visibility and breath limits. Subnautica is a frequently cited trigger ([TechRadar](https://www.techradar.com/news/the-top-10-worst-games-for-thalassophobia)).
**Solutions.** Horizon Forbidden West's Thalassophobia Mode (April 2023) improves underwater visibility and allows indefinite breathing ([Push Square](https://www.pushsquare.com/news/2023/04/horizon-forbidden-west-adds-thalassophobia-mode-making-its-deep-waters-less-foreboding)). Sea of Thieves added similar options ([GameSpot](https://www.gamespot.com/articles/sea-of-thieves-will-now-be-easier-for-players-with/1100-6480375/)) (gap: `phobia.underwater-comfort`). No game implementations were found for trypophobia, emetophobia, needle phobia or claustrophobia.
**Modding.** *Game*-specific: fog, lighting and breath variables.

### Photosensitivity and migraine

#### Photosensitive epilepsy
**Who.** About **1 in 4,000 people**, and many do not know they are photosensitive ([XAG 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118)). About 2% of people with epilepsy and about 10% of adolescents with epilepsy have visually provoked seizures (snippet) ([Fisher et al. 2022](https://repository.essex.ac.uk/34275/1/Epilepsia%20-%202022%20-%20Fisher%20-%20Visually%20sensitive%20seizures%20An%20updated%20review%20by%20the%20Epilepsy%20Foundation.pdf)). The UK Epilepsy Society says about 3% (snippet) ([Epilepsy Society](https://epilepsysociety.org.uk/sites/default/files/2025-04/PhotosensitiveepilepsyApril2025.pdf)).
**Barriers.** XAG 118 defines the triggers:
- Luminance flashes: a change of at least 10%, more than about 3 per second, covering about 20% or more of the screen.
- Saturated-red flashes, under a formula of their own.
- High-contrast stripe patterns over about 20% of the screen.

The luminance and frequency rules agree with WCAG 2.3.1. The **area rules do not**: WCAG 2.2 counts 25% of any 10-degree field of view, about 2.8% of the screen by its own estimate, and it uses a newer red-flash formula ([flash-reduction.md](flash-reduction.md)). Ofcom and ITU-R BT.1702 were not compared line by line ([XAG 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118); [ITU-R BT.1702-3](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1702-3-202311-I!!PDF-E.pdf)).
**Solutions.** XAG 118 says removing triggers "is preferred over splash-screen warnings". `photosensitivity.flash-reduction`: Subnautica has an option to disable light flashes ([Family Gaming Database](https://www.familygamingdatabase.com/accessibility/Subnautica)). Rayman Legends Retold, by contrast, cannot disable flickering (snippet) ([Ubisoft help](https://www.ubisoft.com/en-us/help/rayman-legends-retold/gameplay/article/accessibility-features-in-rayman-legends-retold/000117747)). Pattern reduction (gap: `photosensitivity.pattern-reduction`). Developer tools include EA IRIS and its open-source Unreal Engine 5 plugin from December 2024 ([EA](https://www.ea.com/news/2024-accessibility-patent-pledge)), and Harding FPA ([hardingfpa.com](https://www.hardingfpa.com/)).
**Modding.** *Game*-specific when flashes are authored into effects. *Universal* live-dimming overlays exist, all young and little used: [Tmana/flashguard](https://github.com/Tmana/flashguard) and [Luci0n/FlashGuard](https://github.com/Luci0n/FlashGuard) on Windows, [noflashy](https://github.com/alexdelifer/noflashy) on some Linux Wayland compositors. They work from screen capture, so they act after the game has drawn its image, interface included. No filter inside a commercial game engine was found (corrected 2026-12-17, details in [flash-reduction.md](flash-reduction.md)).

#### Migraine
**Who.** Headache disorders affect about 40% of people (3.1 billion) (snippet) ([WHO](https://www.who.int/news-room/fact-sheets/detail/headache-disorders)). Migraine prevalence is estimated at **14-15%** ([Nature Reviews Neurology](https://www.nature.com/articles/s41582-022-00763-1.pdf)) or **about 25% of adults aged 18-65** ([PubMed 36693999](https://pubmed.ncbi.nlm.nih.gov/36693999/)).
**Barriers.** Flashing ([XAG 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118)). Camera motion and bright light are inferred.
**Solutions.** `photosensitivity.flash-reduction`, the motion features, brightness limiting (gap), and turning off post-processing such as chromatic aberration, grain and depth of field (gap: `vision.post-effects`). There is no clinical evidence that those effects trigger migraine; treat that one as a comfort feature.

### Vestibular disorders and motion sickness

#### Vestibular disorders
**Who.** Vestibular vertigo has a **lifetime prevalence of 7.4%** and a one-year prevalence of 4.9%. It is about three times more common in elderly people and nearly three times more common in women (German data, 2005) ([PMC4069154](https://pmc.ncbi.nlm.nih.gov/articles/PMC4069154)).
**Barriers.** Visual self-motion that conflicts with the vestibular sense ([XAG 117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117)).
**Solutions and modding.** As for motion sickness below.

#### Motion sickness and simulator sickness (flat screen)
**Who.** A widely cited 2012 study reported that **67% of adults and 56% of children** had at least mild motion sickness from video games (second-hand; original unverified) ([MEL](https://melmagazine.com/?p=38706)). Women's severity ratings were 50% higher than men's in an Iowa State study of 150 students ([Iowa State](https://research.iastate.edu/?p=9493)). Gamers report less cybersickness than non-gamers ([Pöhlmann et al. 2024](https://sabgla.github.io/ViajeroProject/assets/pdf/files/9681/P%C3%B6hlmann%20et%20al.%20-%202024%20-%20Is%20Video%20Gaming%20a%20Cure%20for%20Cybersickness%20Gamers%20E.pdf)). In VR the range is 22-80% (VR is out of scope) ([UWaterloo](https://uwaterloo.ca/news/media/researchers-explore-why-some-people-get-motion-sick-playing)).
**Barriers.** XAG 117 lists field of view, camera bob, motion blur, weapon sway, automatic camera centring, camera shake, mouse blur and moving backgrounds. GAG adds any mismatch between controller and camera movement ([GAG](https://gameaccessibilityguidelines.com/full-list/)).
**Solutions.**
- `motion.fov`. Halo Infinite explains that "lower angles reduce the fishbowl effect", and Minecraft goes up to 110°.
- `motion.head-bob`, as an intensity slider in Elder Scrolls Online.
- `motion.camera-shake`, as a 0-100% slider in Halo Infinite.
- `motion.motion-blur`.
- `motion.center-dot`. Cyberpunk 2077 has one ([CDPR](https://support.cdprojektred.com/en/cyberpunk/pc/gameplay/issue/1661/jeobgeunseong)). One player said Dragon Age: The Veilguard's dot made their symptoms worse ([EA forums](https://forums.ea.com/discussions/dragon-age-the-veilguard-discussion-en/motion-sickness/5018929)).
- Weapon sway off (gap: `motion.weapon-sway`).
- Auto-centring off, as in Sea of Thieves (gap: `motion.auto-camera`).
- Camera distance or perspective, as in Assassin's Creed Valhalla (gap: `motion.camera-distance`).
- Animated backgrounds off, as in HyperDot (gap: `motion.background-motion`). Unless noted, all examples are from [XAG 117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117).

**Modding.** *Universal:* centre-dot overlays (Crosshair X, CrossOver, Motion Stabilizer) ([Steam](https://store.steampowered.com/app/1366800); [GitHub](https://github.com/lacymorrow/crossover); [SourceForge](https://sourceforge.net/mirror/motion-stabilizer/)). Their benefit is anecdotal. *Engine:* Unreal Engine.ini settings such as `r.MotionBlur.Max=0` and `r.SceneColorFringe.Max=0`, which work case by case in UE5 ([Steam guide](https://steamcommunity.com/app/1778820/discussions/0/4030223299344075345)). ReShade **cannot** remove an engine's own blur ([ReadShade](https://readshade.github.io/ReadShade/reshade/posteffects.html)). *Game:* shake, bob, sway and FOV, for example the Resident Evil Village FOV and vignette mod ([PC Gamer](https://www.pcgamer.com/how-modders-are-helping-everyone-play-games/)).

### Sensory processing

#### Sensory processing differences and sensory overload (SPD, autism, ADHD)
**Who.** No prevalence was found for sensory processing disorder. The autism and ADHD figures above overlap with this group.
**Barriers.** "Sensory overload from overstimulating audiovisual feedback" ([Sousa et al.](https://www.mdpi.com/2673-7272/6/1/18)), flashing (XAG 118 names sensory processing disorder) and sudden sounds.
**Solutions.** `hearing.volume-channels`, loudness limiting (gap), `photosensitivity.flash-reduction`, post-processing off (gap), HUD declutter (gap) and background motion off (gap). No shipped "calm" or reduced-stimulation preset was found. A profile that switches on these independent features together is a design opportunity (see the framework notes under Gaps in the spec).

### Age-related limitations

#### Combined age-related decline (vision, hearing, dexterity, reaction time, memory)
**Who.** **28-29% of US players are 50 or older**, against 9% in 1999 ([ESA 2025](https://www.theesa.com/wp-content/uploads/2025/09/2025-Healthy-Aging-One-Pager-09-03-25-Digital.pdf)). Several of the conditions above rise sharply with age:
- More than 25% of people over 60 have disabling hearing loss ([WHO](https://www.who.int/news-room/fact-sheets/detail/deafness-and-hearing-loss)). In the US the figure reaches 55% at 75 and over ([NIDCD](https://www.nidcd.nih.gov/health/statistics/quick-statistics-hearing)).
- Essential tremor reaches 5.79% at 65 and over.
- Vestibular vertigo is three times more common in elderly people.
- AMD and most other vision impairment occur after 50.

**Barriers.** Several mild impairments at once, worsening gradually (inferred).
**Solutions.** `vision.text-scale`, `vision.high-contrast`, `hearing.subtitles`, `hearing.volume-channels`, `assist.game-speed`, `motor.timing-window`, `cognition.objective-reminder` and story recap (gap). Profiles matter here. Two models exist: PS5 Game Presets apply system defaults on first boot ([PlayStation](https://playstation.com/en-gb/support/games/how-to-customize-game-presets-on-ps5-consoles)), and the 2026 Access Profiles proposal lets a player store needs once and share only the requested features with each game ([Frontiers 2026](https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2026.1823366/full)).

### Temporary limitations

#### Injury, illness, recovery and medication (arm or wrist injury, ear infection, laryngitis, post-surgery, pregnancy, concussion, eye strain, medication side effects)
**Who.** The Persona Spectrum lists "arm injury" as the temporary counterpart of losing an arm, and a design for one arm also serves "a person with a temporary wrist injury" ([Microsoft](https://inclusive.microsoft.design/articles/inclusive-101-guidebook)). The toolkit's See, Hear and Speak rows (cataract, ear infection, laryngitis) were not confirmed in the fetched text. No gaming data exist for pregnancy, post-surgery play, medication effects or eye strain.
**Barriers and solutions (inferred).** Each maps onto its permanent counterpart:
- Arm injury: one-handed `motor.remap` presets and `motor.hold-to-toggle`.
- Ear infection: `hearing.subtitles` and `hearing.mono-audio`.
- Concussion or migraine attack: flash and motion features, plus `cognition.pause-anywhere`.
- Drowsiness or blurred vision from medication: `vision.text-scale` and `assist.game-speed`.

The key requirement is that features switch on and off quickly and save their settings, which the project's independent, off-by-default rule already gives.

### Situational limitations

#### Noise, muted play and no headset
**Who.** Subtitles were on for **60% of Assassin's Creed Origins players, 70% on PC** ([Ubisoft](https://news.ubisoft.com/en-us/article/324314/how-ubisoft-is-putting-the-spotlight-on-accessibility)). In The Division 2 about 50% had them on, although they were off by default ([Ubisoft 2019](https://news.ubisoft.com/en-us/article/349923/Accessibility-at-Ubisoft-Making-Games-For-Everyone)).
**Solutions.** `hearing.subtitles`, `hearing.captions` and `hearing.sound-visualizer`, following XAG 103's rule that critical audio needs a second channel.

#### One hand busy (carrying a child, eating, holding a phone)
**Who.** **30% of Uncharted 4 players** used one-handed controls (same Ubisoft source).
**Solutions.** One-handed `motor.remap` presets and `cognition.pause-anywhere`.

#### Small screen, handheld PC or couch distance
**Who.** No data found. Steam's "Adjustable Text Size" tag covers menus, HUD, dialogue and subtitles ([Steamworks](https://partner.steamgames.com/doc/accessibility_features?l=english)).
**Solutions.** `vision.text-scale`, `vision.hud-scale` and `hearing.subtitles-style`.

#### Glare and bright surroundings
**Solutions (inferred).** `vision.high-contrast` and `vision.hud-background`.

#### Interruptions
**Solutions.** `cognition.pause-anywhere` (its catalog `needs` already list "sudden interruptions") and `assist.save-anywhere` (gap).

#### Unsafe listening on headsets
**Who.** More than 1 billion young adults are at risk ([WHO](https://www.who.int/news-room/fact-sheets/detail/deafness-and-hearing-loss)).
**Solutions.** Loudness limiting (gap).

#### Non-native language
Covered above under reading, literacy and language. Low bandwidth also appears in the frameworks, but it falls under multiplayer and is out of scope.

## Ten features carry most of the inventory

Counting how many categories each solution serves shows where effort pays off. The table summarises the inventory above; it is not a measured ranking.

| Feature (ID) | Categories served | Best feasible tier |
|---|---|---|
| `hearing.subtitles` / `hearing.subtitles-style` | Hearing, cognitive, literacy, language, age-related, temporary, situational | Engine (restyling); universal speech-only fallback (Live Captions) |
| `assist.game-speed` | Motor, cognitive, chronic illness, age-related, temporary | Engine (Unity `Time.timeScale`) |
| `cognition.pause-anywhere` | Chronic illness, cognitive, hearing (APD), situational, temporary | Engine |
| `motor.hold-to-toggle` / `motor.mash-to-hold` | Motor, chronic illness, temporary | Universal (input layer) |
| `vision.text-scale` | Vision, literacy, age-related, situational | Engine |
| `vision.screen-reader-ui` (TTS output) | Vision, literacy, cognitive (ABI), language | Engine plus game labelling |
| `photosensitivity.flash-reduction` | Photosensitivity, migraine, sensory, cognitive (autism), mental health | Game; engine-level filter under study ([decision 0007](../decisions/0007-flash-reduction-research.md)); young universal overlays exist |
| Motion pack (`motion.*` plus gaps) | Vestibular, migraine, vision (nystagmus, CVI), sensory | Engine (post-processing), game (camera) |
| `hearing.volume-channels` plus loudness limit (gap) | Hearing, sensory, mental health, situational | Game/engine; limiter universal (unverified) |
| `cognition.objective-reminder` | Cognitive, chronic illness (fog), age-related, situational | Game |

Two patterns stand out. First, the cheapest wins are in the input layer and post-processing, which the project can build once for many games. Second, the features that matter most to blind players and cognitively disabled players (narration with game-state labels, scanners, objective reminders, recaps) are inherently game-specific. That is exactly the gap where community mods have proven themselves: dozens of Tolk-based Unity mods ([AccessMods Hub](https://accessmods.github.io/)). The project's rule of two fits this split. Engine code should cover speech output, focus hooks, time scale and post-processing, while per-game work maps game state onto those shared services.

## Gaps in the spec

The following solutions found in the research have no feature ID in `spec/features.yaml`. Proposed IDs follow `<category>.<kebab-name>` using the existing eight categories. **No new category is proposed.** The only candidate would be `communication` (chat speech-to-text and text-to-speech, ping systems, voice-chat captions), and those features exist only in multiplayer, which the project's hard rules exclude. If that rule ever changes, a `communication` category would be justified, because XAG 119 and the GAG Speech section form a coherent group of their own. Speech *input* alternatives fit under `motor` (input), and translation under `cognition` (W3C COGA includes language and literacy).

| Proposed ID | What the player gets | Main conditions | Scope | Evidence |
|---|---|---|---|---|
| `vision.magnifier` | On-demand zoom of part of the screen | Low vision, central loss | universal | TLOU2 screen magnifier; Windows Magnifier |
| `vision.ocr-speech` | Any on-screen text read aloud through OCR | Blindness (last resort), low vision, dyslexia, low literacy | universal | NVDA content recognition; Argus prototype |
| `vision.interact-cue` | A sound plays when an interaction prompt appears | Blindness, low vision | game | GoW Ragnarök; MK11 |
| `vision.state-sonification` | HUD and gameplay state (meters, distance, attack height) conveyed by sound | Blindness | game | SF6; Killer Instinct (XAG 103) |
| `vision.audio-description` | Narrated description of cutscenes | Blindness | game | Mortal Kombat 1; GTA VI preview; GAG Advanced |
| `vision.crosshair-style` | Choice of crosshair colour, size and shape | Low vision, CVD | game (universal overlay possible) | GAG Intermediate |
| `vision.brightness-limit` | Caps overall brightness and bright UI | Photophobia, migraine | universal (partial) | Windows filters; inferred need |
| `vision.hud-layout` | Moves HUD elements toward the centre or eye-line | Field loss, hemianopia | game | GAG "Allow interfaces to be rearranged" and "eye-line" items |
| `vision.post-effects` | Turns off chromatic aberration, film grain, depth of field, vignette, lens flare and bloom | Migraine, low vision, motion sickness, sensory | engine | UE `r.SceneColorFringe.Max=0`; Nexus mods; Halo Infinite full-screen effects slider |
| `hearing.live-captions` | Speech-recognition captions of game audio when native subtitles are missing | Deaf, HoH, APD | universal | Windows 11 Live Captions |
| `hearing.threat-indicators` | Directional indicators for incoming damage and enemy detection | Deaf, HoH, single-sided deafness, field loss | game | TLOU2 awareness indicators; Grounded damage halo |
| `hearing.haptic-cues` | Vibration patterns for important audio events | Deaf, deafblind | game (audio-to-haptics universal) | TLOU2 combat and guitar vibration; Razer Sensa |
| `hearing.dialogue-priority` | Background sound ducked while dialogue plays | HoH, cochlear implant users, APD | engine (unverified) | GAG "Keep background noise to minimum during speech" |
| `hearing.loudness-limit` | Compresses peaks and caps sudden loud sounds | Tinnitus, hyperacusis, PTSD, sensory, unsafe listening | universal (unverified) | No game example sourced |
| `hearing.sign-language` | Sign-language interpreter overlay for cutscenes | Deaf sign-language users | game (low feasibility) | Forza Horizon 5; XAG 104; GAG Advanced |
| `motor.sensitivity` | Analogue and mouse sensitivity, curves, deadzones, separate axes | Tremor, Parkinson's, CP | universal / game | XAG 107 (±50%); Halo Infinite |
| `motor.input-filter` | Debounce, post-acceptance delay, activation on release | Tremor, Parkinson's, CP | universal | GAG Advanced 0.5 s cool-down; XAG 107 up-event |
| `motor.macro` | One input triggers a sequence or chord | Reduced reach, one-handed, DCD | universal | GAG "Provide a macro system" |
| `motor.simplified-controls` | Alternative control scheme with fewer, simpler inputs | Reduced reach, DCD, cognitive | game | SF6 Modern; GAG "Ensure controls are as simple as possible…" |
| `motor.copilot` | Two controllers act as one | Tetraplegia, ALS, CP, children with carers | universal | Xbox Controller Assist (Copilot) |
| `motor.aim-assist` | Lock-on, auto-target or snap to targets | Tremor, SCI, CP, diplopia | game | TLOU2 lock-on; GoW Puzzle Aim Assist |
| `motor.digital-only` | Every action, camera and menu operable with digital presses (keyboard-only, arrow-key look) | Switch users, tremor, blindness (keyboard navigation) | engine / game | XAG 107; Grounded arrow-key look |
| `motor.drag-alternative` | Click-to-move instead of drag or path gestures | Tremor, limited dexterity | game | Wasteland 2 (XAG 107) |
| `motor.speech-input-alternative` | A button alternative for every voice command | Speech impairments, AAC users | game / engine | GAG Speech Basic |
| `cognition.controls-reminder` | Current controls shown on demand | Memory, dementia, ABI, autism | game / engine | GAG "Indicate / allow reminder of controls during gameplay" |
| `cognition.story-recap` | Summary of story so far and recent events | Dementia, ABI, ME/CFS fog, returning players | game | GAG "…provide summaries of progress" |
| `cognition.puzzle-hints` | Graduated hints, adjustable in both directions | Intellectual disability, cognitive | game | GoW Ragnarök PC hint-frequency setting (2024) |
| `cognition.hud-declutter` | Hide non-interactive HUD elements | ADHD, CVI, sensory | game / engine | GAG Advanced "hide all non interactive elements" |
| `cognition.number-alternatives` | Bars, icons or comparisons instead of raw numbers | Dyscalculia | game | COGA "Provide Alternatives for Numerical Concepts" |
| `cognition.text-translation` | Overlay translation of on-screen text | Non-native readers | universal (OCR) / engine (hook) | Translumo; LunaTranslator; RSTGameTranslation |
| `assist.navigation-assist` | One input points the camera or a path toward the objective | Blindness, intellectual disability, memory | game | TLOU2 navigation assistance; GoW |
| `assist.save-anywhere` | Save at any time, plus frequent autosave | ME/CFS, MS, POTS, ADHD, interruptions | game | GAG autosave and manual save; AGI "Save Anytime"; APX "Save Early, Save Often" |
| `assist.offer-after-failure` | Optional assist offered after repeated failure | Everyone who does not open menus | game | Nintendo Super Guide (8 deaths); Rayman Fairy Blessing |
| `assist.auto-play` | The game plays a section, and the player can take over at any time | Severe motor, cognitive | game | Nintendo Super Guide |
| `assist.enemy-behavior` | Tunes enemy aggression (no flanking, stealth help) | Motor, cognitive, anxiety | game | TLOU2 "Enemies don't flank", "Invisible while prone" |
| `assist.infinite-stamina` | Removes stamina and breath limits | Motor, fatigue | game | Celeste Assist Mode |
| `photosensitivity.pattern-reduction` | Softens high-contrast stripe and grid patterns | PSE, migraine | game | XAG 118 spatial-pattern rule; IRIS pattern detection |
| `motion.weapon-sway` | Turns off weapon sway | Motion sickness, vestibular | game | XAG 117 |
| `motion.auto-camera` | Turns off automatic camera centring | Motion sickness | game | Sea of Thieves (XAG 117) |
| `motion.camera-distance` | Camera distance or first/third-person choice | Motion sickness | game | Assassin's Creed Valhalla; XAG 117 |
| `motion.background-motion` | Turns off animated backgrounds and moving UI | Motion sickness, nystagmus, CVI, ADHD, sensory | game / engine | HyperDot (XAG 117); GAG "turn off / hide background movement" |
| `phobia.content-warnings` | Advance warnings of triggers (jump scares, themes) | PTSD, anxiety, phobias, eating disorders | universal (external database) | Does the Dog Die |
| `phobia.startle-reduction` | Removes or softens jump scares and sudden loud stingers | Anxiety, PTSD, autism, hyperacusis | game | GAG Advanced "Avoid any sudden unexpected movement or events"; no native toggle found |
| `phobia.underwater-comfort` | Clearer deep water and no breath limit | Thalassophobia | game | Horizon Forbidden West; Sea of Thieves |

Several findings are **parameters or mechanisms, not new features**:
- `hearing.subtitles-style` needs a `direction-indicators` parameter (TLOU2, GoW Ragnarök, XAG 104), and should support turning subtitles on before the first sound plays (XAG 104).
- `vision.readable-font` needs letter, word and line spacing parameters following the BDA guide.
- `vision.colorblind-filter` needs its `achromatopsia` mode to be a luminance-contrast mode rather than a recolour (see below).
- Three framework-level capabilities have no feature ID and probably should not get one. **Profiles and presets** switch several independent features at once, as in God of War Ragnarök's vision preset and The Last of Us Part II's hearing preset, and the project's own "shared player profile" goal. An **accessible installer** follows AccessModsInstaller and Accessible Stardew Setup. **Accessibility on first launch** follows the Xbox tag of that name.
- Out of scope under the no-multiplayer rule: chat STT/TTS (XAG 119), ping systems, voice-chat captioning (CaptionsRush) and sound-radar overlays.

### Catalog entries the research contradicts or corrects

1. **`vision.colorblind-filter`.** The ref quotes "Ensure no essential information is conveyed by a colour alone". The verbatim GAG title is "Ensure no essential information is conveyed by a **fixed** colour alone" ([GAG](https://gameaccessibilityguidelines.com/full-list/)). The `achromatopsia` enum value also clashes with the summary ("Recolors the image"): recolouring cannot help total colour blindness, which needs luminance tuning such as ReShade Monochrome ([ReShade forum](https://www.reshade.me/forum/suggestions/4222-achromatopsia-features)). Implementations must compensate, not simulate.
2. **`motor.hold-to-toggle`.** The ref title differs from GAG's "Avoid / provide alternatives to **requiring buttons to be held down**". `scope: engine` understates feasibility: input-layer toggles in Steam Input and reWASD make it *universal* for many games. Their limit is that they are blind to game state and cannot update prompts, so engine and game versions still matter. Better `seen-in` references are The Last of Us Part II (per-action hold or toggle) and The Long Dark (all holds become presses) ([XAG 107](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/107)).
3. **`motor.mash-to-hold`.** `scope: engine` likewise understates it: "turbo while held" in external mappers is universal. Native references: The Last of Us Part II's "Repeated button press: Hold" and Gears 5's Button Tap Challenges.
4. **`motor.auto-fire`.** The entry merges two different things. Input-layer turbo is *universal*. Rayman's Autoshoot fires only "when the dragon is within range of a target", which is target-aware and *game*-specific ([MonsterVine](https://monstervine.com/2026/09/rayman-legends-retold-accessibility-features-gameplay/)). The summary should say which one is meant, or the entry should be split.
5. **`motion.fov`.** The summary says "Lets the player widen the field of view". XAG 117 asks for an *adjustable* FOV, because the right value depends on viewing distance, and Halo Infinite tells players that "lower angles reduce the fishbowl effect". Players with field loss may also need different values (GAG). The summary should say "adjust".
6. **`phobia.content-filter`.** The `deep-water` subject does not fit "hides or replaces content". The reference implementation, Horizon Forbidden West's Thalassophobia Mode, changes visibility and breath instead ([Push Square](https://www.pushsquare.com/news/2023/04/horizon-forbidden-west-adds-thalassophobia-mode-making-its-deep-waters-less-foreboding)). Move it to `phobia.underwater-comfort`, or widen the summary.
7. **`assist.skip-section`.** The `seen-in: Celeste (Assist Mode)` ref is not supported. The sources describe Celeste's Assist Mode as game speed, infinite stamina, extra dashes and invincibility, with no skip ([Wikipedia](https://en.wikipedia.org/wiki/Celeste_(video_game))). Verified references are The Last of Us Part II's Skip Puzzle option ([Naughty Dog](https://feedback.naughtydog.com/hc/en-us/articles/22879851784084-Can-puzzles-be-skipped-to-further-story-progression)) and Marvel's Spider-Man's puzzle skips ([Inverse](https://www.inverse.com/gaming/best-accessible-games-gaad-2021)).
8. **`vision.screen-reader-ui`.** `seen-in: AccessMods UnityAccessibilityLib` breaks the spec's own definition, under which `seen-in` means games that ship the option natively. UnityAccessibilityLib is a library. Native references: Diablo IV (built-in reader plus NVDA and JAWS) and Forza Motorsport (Screen Narrator). The library could go in a design note instead.
9. **`photosensitivity.flash-reduction`.** It is missing XAG 118, the most concrete source. A single `max-change` parameter cannot express XAG 118's rule, which combines luminance change (10%), frequency (more than 3 per second), area (about 20% of the screen) and a separate red-flash formula. Universal live overlays exist but are young and depend on screen capture ([flash-reduction.md](flash-reduction.md)).
10. **`motion.camera-shake`.** `scope: engine` is optimistic. The research classes shake, bob and sway as mostly game-specific, sometimes reachable through engine camera-shake classes.
11. **`motion.center-dot`.** The research does not contradict this entry, but the evidence is anecdotal, and one player reported that Veilguard's dot worsened symptoms. Keep it optional and adjustable, as the spec already requires.

## Known gaps

The researchers could not source the following.
- **Prevalence:** gamer-specific prevalence for any condition, and the methods behind Xbox's 429M and AbleGamers' 46M. CVD by subtype. Achromatopsia, photophobia, adult hemianopia and tunnel vision. ALS/MND, cerebral palsy, muscular dystrophy, SMA, RSI and carpal tunnel, rheumatoid arthritis, POTS and hEDS. Dysarthria, mutism and AAC users. Sensory processing disorder. Individual phobias. Adult APD. Intellectual disability. Sign-language users. The share of players using non-native languages. Long COVID, where sources conflict.
- **Game-specific research:** none was found for nystagmus, CVI, diplopia, hemianopia, tinnitus or hyperacusis, cochlear implants, deafblindness, voice-command accessibility, dyscalculia, DCD, TBI or stroke, dementia, or links between anxiety or depression and game design. No measured comparison of external tools against native features was found.
- **Not covered at all:** aphasia, and the 2012 non-VR motion-sickness study (cited only second-hand).
- **Tools and frameworks:** no generic engine-level mod for sound-effect captions, subtitle restyling or mono downmix. Real-time flash-dimming overlays were missed by the first version of this inventory and are now listed in [flash-reduction.md](flash-reduction.md). No loudness limiter documented for games. Unreal (UE4SS, global time dilation) and Godot accessibility tooling were not surveyed. No anti-cheat vendor policy on macros or overlays was found (relevant only outside this project's scope). Flawless Widescreen was not verified.
- **Guidelines:** XAG 101 and 102 numeric thresholds, XAG 108-116 and XAG 123 deep dives, the BBC subtitle values, and the per-tag AGI criteria were not fetched.
- **Recent releases:** Rayman Legends Retold (3 December 2026) has no post-launch accessibility review yet. Its features rest on pre-launch coverage and on pages that would not render. One store page lists a conflicting date.

## Conclusion

The inventory changes how a feature catalog should be prioritised. It is tempting to rank features by the size of the diagnosed group they serve. The data instead favour features that serve many categories at once and can be built once per engine or once for the whole input layer. Subtitles, game speed, pause, hold and mash removal, text scaling and post-processing control together touch every category except phobias. The second lesson concerns honesty about tiers. The most life-changing features for blind and cognitively disabled players cannot be universal, because they need game state: what an object is, where the objective lies, what just happened. The project's leverage there comes from shared engine services (speech output, focus hooks, time control) that make each per-game mod cheaper, not from pretending one overlay can do it all.

The catalog is close to complete for the "classic" barriers. Its real gaps are in four areas: sensory regulation (loudness limiting, startle reduction, post-processing), cognitive continuity (recaps, controls reminders, save anywhere, graduated hints), the motor input filters that guidelines specify precisely (debounce, sensitivity, macros, co-pilot), and blind-specific gameplay audio (interact cues, state sonification). One opening appeared unclaimed by any existing tool when this was written: a universal OCR read-aloud for players with low literacy, dyslexia or cognitive disabilities. Player-side flash dimming, first listed here as unclaimed, does exist as young overlay projects; what was not found is a filter inside a game engine, or an independent comparison of these filters ([flash-reduction.md](flash-reduction.md)).

## Sources

**Cross-cutting frameworks and statistics**
- [WHO: Disability and health](https://who.int/health-topics/disability)
- [Xbox Wire, 9 Jul 2025 (AGI tags, 429M)](https://news.xbox.com/2025/07/09/accessible-games-initiative-tags-xbox-interview/)
- [Xbox Wire, 15 May 2024 (GAAD)](https://news.xbox.com/en-us/2024/05/15/xbox-global-accessibility-awareness-day-2024/)
- [PocketGamer.biz, Devcom 2019](https://www.pocketgamer.biz/devcom-2019-26-of-the-us-has-a-disability-that-affects-them-playing-games)
- [May et al., Access Profiles, Frontiers in Computer Science 2026](https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2026.1823366/full)
- [Ubisoft News 2018: subtitles and one-handed controls](https://news.ubisoft.com/en-us/article/324314/how-ubisoft-is-putting-the-spotlight-on-accessibility)
- [Ubisoft News 2019](https://news.ubisoft.com/en-us/article/349923/Accessibility-at-Ubisoft-Making-Games-For-Everyone)
- [Sony Interactive: Naughty Dog accessible storytelling](https://sonyinteractive.com/en/news/blog/naughty-dog-blazes-the-trail-for-accessible-storytelling/)
- [Microsoft Inclusive Toolkit manual](https://download.microsoft.com/download/b/0/d/b0d4bf87-09ce-4417-8f28-d60703d672ed/inclusive_toolkit_manual_final.pdf)
- [Microsoft Inclusive 101](https://inclusive.microsoft.design/articles/inclusive-101-guidebook)
- [Game Accessibility Guidelines, full list](https://gameaccessibilityguidelines.com/full-list/)
- [Xbox Accessibility Guidelines index (docs.xbox.com)](https://docs.xbox.com/build/game-principles/accessibility/xbox-accessibility-guidelines)
- [Xbox Accessibility Feature Tags (AGI)](https://docs.xbox.com/build/game-principles/accessibility/accessibility-feature-tags)
- [Steamworks: Accessibility Features](https://partner.steamgames.com/doc/accessibility_features?l=english)
- [AbleGamers APX access patterns](https://accessible.games/accessible-player-experiences/access-patterns/)
- [AbleGamers APX one-sheet](https://accessible.games/wp-content/uploads/2022/04/AbleGamers-APX-OneSheet.pdf)
- [ESA 2025 Healthy Aging one-pager](https://www.theesa.com/wp-content/uploads/2025/09/2025-Healthy-Aging-One-Pager-09-03-25-Digital.pdf)
- [PlayStation: PS5 Game Presets](https://playstation.com/en-gb/support/games/how-to-customize-game-presets-on-ps5-consoles)
- [AccessMods Hub](https://accessmods.github.io/)
- [GamesRadar: DMCA accessibility exemption lapse](https://www.gamesradar.com/games/the-same-us-copyright-office-decision-that-struck-down-a-major-game-preservation-effort-also-quietly-reversed-a-historic-dmca-win-for-accessibility-advocates)
- [PC Gamer: How modders are helping everyone play games](https://www.pcgamer.com/how-modders-are-helping-everyone-play-games/)

**Vision**
- [WHO: Blindness and vision impairment](https://www.who.int/news-room/fact-sheets/detail/blindness-and-visual-impairment)
- [NEI: Color blindness](https://www.nei.nih.gov/eye-health-information/eye-conditions-and-diseases/color-blindness)
- [MDPI Healthcare 2025 (CVD)](https://www.mdpi.com/2227-9032/13/16/2031)
- [PubMed 22472762 (CVD by ancestry)](https://pubmed.ncbi.nlm.nih.gov/22472762/)
- [Wong et al. 2014, AMD (PubMed 25104651)](https://pubmed.ncbi.nlm.nih.gov/25104651/)
- [Nystagmus prevalence (PubMed 19458336)](https://pubmed.ncbi.nlm.nih.gov/19458336/)
- [CVI cohort, Indian J Ophthalmol](https://www.ovid.com/jnls/ijo/fulltext/10.4103/ijo.ijo_801_22~cerebral-visual-impairment-in-children-multicentric-study)
- [Acta Ophthalmologica 2024 (CVI)](https://onlinelibrary.wiley.com/doi/full/10.1111/aos.16700)
- [PMC6300329 (hemianopia)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6300329/)
- [JAMA Ophthalmology (diplopia)](https://jamanetwork.com/journals/jamaophthalmology/fullarticle/2657477)
- [PMC4414695 (convergence insufficiency)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4414695)
- [RNIB 2026 IGD executive summary](https://www.activision.com/cdn/research/RNIB-2026-IGD-Executive-summary.pdf)
- [Can I Play That?: Street Fighter 6](https://caniplaythat.com/2023/06/14/street-fighter-6-accessibility-review/)
- [Can I Play That?: Mortal Kombat 11](https://caniplaythat.com/2019/06/29/blindality-mortal-kombat-11-blind-accessibility-review/)
- [Can I Play That?: Until Dawn remake](https://caniplaythat.com/2025/07/25/until-dawn-remake-accessibility-review/)
- [Inviocean: Ninja Gaiden 4](https://inviocean.com/play/ninja-gaiden-4-blind-accessibility/)
- [PlayStation: TLOU Part II accessibility](https://www.playstation.com/en-us/games/the-last-of-us-part-ii/accessibility/)
- [PlayStation Blog: TLOU Part II features](https://blog.playstation.com/2020/06/09/the-last-of-us-part-ii-accessibility-features-detailed/)
- [PlayStation Blog: GoW Ragnarök features](https://blog.playstation.com/2022/05/19/god-of-war-ragnarok-accessibility-features-revealed/)
- [PlayStation: GoW Ragnarök accessibility](https://www.playstation.com/en-us/games/god-of-war-ragnarok/accessibility/)
- [Xbox Wire: Forza Motorsport Blind Driving Assists](https://news.xbox.com/en-us/2023/04/27/forza-motorsport-accessibility-features-blind-driving/)
- [VGC: blind player wins with BDA](https://videogameschronicle.com/news/blind-player-tries-out-forza-motorsports-blind-drive-assist-feature-wins-a-race-using-it)
- [Blizzard: Diablo IV accessibility](https://news.blizzard.com/en-us/article/23954932/combatting-demons-with-accessibility-in-diablo-iv)
- [GINX: Diablo IV options](https://www.ginx.tv/en/diablo-4/accessibility-options)
- [XAG 103 (Killer Instinct example)](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103)
- [ResetEra: Mortal Kombat 1 accessibility](https://www.resetera.com/threads/mortal-kombat-1-accessibility-features-a11y.763463/)
- [Blind-accessible games list](https://github.com/Molitvan/blind-accessible-games-list)
- [Factorio Access](https://mods.factorio.com/mod/FactorioAccess)
- [Tangledeep Access](https://github.com/Destranis/tangledeep_access)
- [Outer Wilds Access](https://github.com/PlatinumTsuki/OuterWildsAccess)
- [Vigil (Roadwarden)](https://github.com/EarthboundPromoter/Vigil)
- [NVDA user guide](https://www.nvaccess.org/files/nvda/documentation/userGuide.html)
- [Argus poster, GI 2026](https://cs.uwaterloo.ca/~dvogel/gi2026/posters/1031c.pdf)
- [Microsoft Support: Make Windows easier to see](https://support.microsoft.com/en-us/help/4091364)
- [ReShade Daltonize thread](https://reshade.me/forum/shader-suggestions/1331-daltonize-shader)
- [ReShade achromatopsia thread](https://www.reshade.me/forum/suggestions/4222-achromatopsia-features)
- [Pizza Tower colourblind mod](https://www.nexusmods.com/pizzatower/mods/17)
- [Factorio colorblind_ultimate](https://mods.factorio.com/mod/colorblind_ultimate/dependencies?direction=in)
- [Steam Workshop comment (simulation vs correction)](https://steamcommunity.com/sharedfiles/filedetails/comments/3307246937)
- [Hellblade highlight mod listing](https://www.nexusmods.com/hellbladesenuassacrifice/?tab=random)
- [Can I Play That?: Rayman Legends Retold](https://caniplaythat.com/2026/09/29/ubisoft-tells-all-about-accessibility-in-rayman-legends-retold/)
- [Final Weapon: Rayman Legends Retold](https://finalweapon.net/2026/09/22/rayman-legends-retold-reveals-game-overview-trailer-and-accessibility-features/)

**Hearing and speech**
- [WHO: Deafness and hearing loss](https://www.who.int/news-room/fact-sheets/detail/deafness-and-hearing-loss)
- [NIDCD: Quick statistics about hearing](https://www.nidcd.nih.gov/health/statistics/quick-statistics-hearing)
- [NIDCD: Voice, speech, language statistics](https://www.nidcd.nih.gov/health/statistics/quick-statistics-voice-speech-language)
- [NIDCD archived page (2008)](https://webarchive.library.unt.edu/eot2008/20080916055732/http://www.nidcd.nih.gov/health/statistics/vsl.asp)
- [Golub et al. 2018 (unilateral hearing loss)](https://zendy.io/title/10.1002/lary.27017)
- [Ren et al. 2021 (hyperacusis)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8446270/)
- [APD prevalence (PubMed 27718346)](https://pubmed.ncbi.nlm.nih.gov/27718346)
- [WFDB global report 2018](https://wfdb.eu/wp-content/uploads/2019/04/WFDB-global-report-2018.pdf)
- [WFDB 2nd global report 2023](https://www.senseinternational.org.uk/wp-content/uploads/2023/09/ENG_WFDB-2nd-Global-Report_-FINAL-V6.pdf)
- [arXiv 1805.11352 (players with disabilities survey)](https://arxiv.org/pdf/1805.11352)
- [XAG 103](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/103)
- [XAG 104](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/104)
- [XAG 105](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/105)
- [XAG 119](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/119)
- [Can I Play That?: Red Dead Redemption 2 deaf review](https://caniplaythat.com/2019/02/19/deaf-game-review-red-dead-redemption-2/)
- [EA Answers: one-ear deaf gamer](https://answers.ea.com/t5/General-Discussion/One-ear-Deaf-gamer/td-p/7531603)
- [GameSpot: Fortnite visualize sound effects](https://www.gamespot.com/articles/how-to-use-visualize-audio-effects-in-fortnite/1100-6498314/)
- [Microsoft Support: Live captions](https://support.microsoft.com/windows/use-live-captions-to-better-understand-audio-b52da59c-14b8-4031-aeeb-f6a47e6055df)
- [Microsoft Support: Make Windows easier to hear](https://support.microsoft.com/accessibility/windows/make-windows-easier-to-hear)
- [Razer Sensa](https://razer.com/technology/razer-sensa)
- [Game Studies: linguistic ableism](https://gamestudies.org/2302/articles/burrellkim)
- [Kara et al. 2024 (children who stutter)](https://www.ebsco.com/articles/communication-and-mass-media/79d3c289-f4e7-56f4-913d-cfdd19779730/comparison-of-participation-in-online-games-and-communication-experiences-of-school-age-children-who-do-and-do-not-stutter-exploratory-study)
- [Swansea: voice input and disfluency](https://cronfa.swansea.ac.uk/Record/cronfa60384/Download/60384__24542__0b1426fe870d48a292915994d9139f2a.pdf)
- [GamesRadar: Apex ping patent pledge](https://www.gamesradar.com/ea-secures-a-patent-for-the-apex-legends-ping-system-and-its-giving-it-away-for-free)
- [Xbox Wire: party chat transcription and synthesis](https://news.xbox.com/en-us/2021/05/12/introducing-party-chat-speech-transcription-and-synthesis/)

**Motor, physical and chronic illness**
- [XAG 107 Input](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/107)
- [CDC: Disability impacts all of us](https://www.cdc.gov/disability-and-health/articles-documents/disability-impacts-all-of-us-infographic.html)
- [WHO: Spinal cord injury](https://www.who.int/news-room/fact-sheets/detail/spinal-cord-injury)
- [Lancet Neurology GBD SCI](https://www.thelancet.com/journals/laneur/article/PIIS1474-4422(23)00287-9/fulltext)
- [Tremor journal 2024 (essential tremor)](https://tremorjournal.org/articles/10.5334/tohm.632)
- [PMC12028286 (ET and PD)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12028286/)
- [MSIF Atlas of MS 3rd ed.](https://www.msif.org/wp-content/uploads/2020/10/Atlas-3rd-Edition-Epidemiology-report-EN-updated-30-9-20.pdf)
- [MS News Today, Oct 2026](https://multiplesclerosisnewstoday.com/news-posts/2026/10/01/3-million-people-living-ms-globally-report-shows/)
- [WHO: Osteoarthritis](https://www.who.int/news-room/fact-sheets/detail/osteoarthritis)
- [WHO musculoskeletal fact sheet (mirror)](https://mca.essensys.ro/news-room/fact-sheets/detail/musculoskeletal-conditions)
- [NCBI Bookshelf (fibromyalgia)](https://www.ncbi.nlm.nih.gov/books/NBK607384/)
- [Psychiatrist.com (ME/CFS CDC report)](https://www.psychiatrist.com/news/new-cdc-report-reveals-higher-than-expected-chronic-fatigue-cases/)
- [PNAS 2025 (ME/CFS, long COVID, POTS)](https://www.pnas.org/doi/10.1073/pnas.2426874122)
- [PMC11410636 (hypermobility)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11410636/)
- [Steamworks: Steam Input for players](https://partner.steamgames.com/doc/features/steam_controller/getting_started_for_players?l=english)
- [Xbox Adaptive Controller](https://www.xbox.com/en-us/accessories/controllers/xbox-adaptive-controller)
- [Xbox accessibility (Controller Assist)](https://www.xbox.com/en-IE/community/for-everyone/accessibility)
- [LifeZest: adaptive controllers](https://lifezest.co/adaptive-gaming-controllers/)
- [United Spinal Accessible Gaming Guide](https://unitedspinal.org/pdf/Accessible_Gaming_Guide.pdf)
- [Talon Voice](https://talonvoice.com/?fileGuid=sFMARu7MFl4RkDcW)
- [Hands-free gaming forum thread](https://discourse.zone/t/accessibility-hacks-adventures-in-hands-free-gaming/25840)
- [Dexerto: SF6 Modern controls](https://www.dexerto.com/street-fighter/how-to-use-modern-controls-street-fighter-6-2157503/)
- [MonsterVine: Rayman Autoshoot and automatic actions](https://monstervine.com/2026/09/rayman-legends-retold-accessibility-features-gameplay/)
- [Noisy Pixel: Rayman Fairy Blessing](https://noisypixel.net/rayman-legends-retold-accessibility-fairy-blessing-arachnophobia-mode/)
- [Unity Time.timeScale](https://docs.unity.com/en-us/engine/6000.3/script-reference/unityengine/time/timescale)
- [Thunderstore DspGameSpeed](https://thunderstore.io/c/dyson-sphere-program/p/dsp-mods/DspGameSpeed)

**Cognitive, neurodivergent, literacy and language**
- [Sousa et al., Disabilities 6(1):18, 2026](https://www.mdpi.com/2673-7272/6/1/18)
- [W3C COGA](https://www.w3.org/TR/coga-usable/)
- [Song et al. 2021 (adult ADHD)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7916320)
- [PMC11859750 (ADHD umbrella review)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11859750/)
- [WHO: Autism](https://www.who.int/news-room/fact-sheets/detail/autism-spectrum-disorders)
- [CBS News: CDC ADDM 2025](https://www.cbsnews.com/news/autism-rate-cdc-study-2025)
- [CDC: Down syndrome](https://www.cdc.gov/birth-defects/living-with-down-syndrome)
- [WHO: Dementia](https://www.who.int/news-room/fact-sheets/detail/dementia)
- [eClinicalMedicine (young-onset dementia)](https://www.thelancet.com/journals/eclinm/article/PIIS2589-5370(24)00447-4/fulltext)
- [GBD 2021 stroke](https://openaccess.city.ac.uk/id/eprint/33823/1/GBD%202021%20Stroke%20and%20risk%20factors%20.pdf)
- [PMC8238020 (TBI)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8238020/)
- [Butterworth (dyscalculia)](https://siegler.tc.columbia.edu/wp-content/uploads/2026/03/butterworth.pdf)
- [Shalev (dyscalculia)](https://mathcognitionucsf.github.io/dyscalculia/shalev_prevalence.pdf)
- [PMC11464289 (DCD)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11464289/)
- [PMC8870220 (dyslexia)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8870220/)
- [BDA Dyslexia Style Guide 2023](https://cdn.bdadyslexia.org.uk/uploads/documents/Advice/style-guide/BDA-Style-Guide-2023.pdf?v=1680514568)
- [UNESCO ILD 2025 factsheet](https://www.unesco.org/sites/default/files/medias/fichiers/2025/09/ild-2025-factsheet.pdf)
- [PlayStation Blog: Spider-Man 2 accessibility](https://blog.playstation.com/2023/09/28/marvels-spider-man-2-builds-on-accessibility-in-previous-titles-and-introduces-new-features/)
- [Wikipedia: Celeste](https://en.wikipedia.org/wiki/Celeste_(video_game))
- [Naughty Dog: Skip puzzle](https://feedback.naughtydog.com/hc/en-us/articles/22879851784084-Can-puzzles-be-skipped-to-further-story-progression)
- [Inverse: GAAD 2021 (Spider-Man puzzle skips)](https://www.inverse.com/gaming/best-accessible-games-gaad-2021)
- [Translumo](https://github.com/vzb3nf7u/translumo)
- [RSTGameTranslation](https://github.com/thanhkeke97/RSTGameTranslation)
- [LunaTranslator issue #2575](https://github.com/HIllya51/LunaTranslator/issues/2575)

**Mental health, phobias, photosensitivity, motion and sensory**
- [WHO: Mental disorders](https://www.who.int/news-room/fact-sheets/detail/mental-disorders)
- [NIMH: Specific phobia](https://www.nimh.nih.gov/health/statistics/specific-phobia)
- [NIMH: PTSD](https://www.nimh.nih.gov/health/statistics/post-traumatic-stress-disorder-ptsd)
- [NIMH: OCD](https://www.nimh.nih.gov/health/statistics/obsessive-compulsive-disorder-ocd)
- [Does the Dog Die: What Remains of Edith Finch](https://doesthedogdie.com/media/15941)
- [VICE: spiders as an accessibility problem](https://vice.com/en/article/spiders-are-a-popular-video-game-monster-theyre-also-an-accessibility-problem)
- [GameSpot: Grounded arachnophobia](https://gamespot.com/articles/grounded-lets-you-make-the-spiders-less-terrifying/1100-6480035/)
- [PC Gamer: Hogwarts Legacy arachnophobia mode](https://www.pcgamer.com/hogwarts-legacy-arachnophobia-mode)
- [Game*Spark: Hogwarts Legacy fan mod](https://www.gamespark.jp/article/2023/02/11/126990.html)
- [Satisfactory wiki: Arachnophobia mode](https://satisfactory.wiki.gg/wiki/Arachnophobia_mode)
- [Ubisoft News: Rayman Legends Retold accessibility spotlight](https://news.ubisoft.com/en-us/article/1EDh3olZPQOlu31obBGdP1/rayman-legends-retold-accessibility-spotlight)
- [Ubisoft help: Rayman Legends Retold accessibility](https://www.ubisoft.com/en-us/help/rayman-legends-retold/gameplay/article/accessibility-features-in-rayman-legends-retold/000117747)
- [Nexus: Skyrim arachnophobia mod 26468](https://www.nexusmods.com/skyrim/mods/26468)
- [TechRadar: thalassophobia games](https://www.techradar.com/news/the-top-10-worst-games-for-thalassophobia)
- [Push Square: Horizon Forbidden West Thalassophobia Mode](https://www.pushsquare.com/news/2023/04/horizon-forbidden-west-adds-thalassophobia-mode-making-its-deep-waters-less-foreboding)
- [GameSpot: Sea of Thieves underwater phobia options](https://www.gamespot.com/articles/sea-of-thieves-will-now-be-easier-for-players-with/1100-6480375/)
- [XAG 117 Visual distractions and motion](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117)
- [XAG 118 Photosensitivity](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118)
- [Fisher et al. 2022, Epilepsia](https://repository.essex.ac.uk/34275/1/Epilepsia%20-%202022%20-%20Fisher%20-%20Visually%20sensitive%20seizures%20An%20updated%20review%20by%20the%20Epilepsy%20Foundation.pdf)
- [Epilepsy Society: Photosensitive epilepsy](https://epilepsysociety.org.uk/sites/default/files/2025-04/PhotosensitiveepilepsyApril2025.pdf)
- [ITU-R BT.1702-3](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1702-3-202311-I!!PDF-E.pdf)
- [EA 2024 accessibility patent pledge (IRIS UE5 plugin)](https://www.ea.com/news/2024-accessibility-patent-pledge)
- [Harding FPA](https://www.hardingfpa.com/)
- [WCAG 2.2, success criterion 2.3.1](https://www.w3.org/TR/WCAG22/#three-flashes-or-below-threshold)
- [Tmana/flashguard](https://github.com/Tmana/flashguard)
- [Luci0n/FlashGuard](https://github.com/Luci0n/FlashGuard)
- [alexdelifer/noflashy](https://github.com/alexdelifer/noflashy)
- [Family Gaming Database: Subnautica](https://www.familygamingdatabase.com/accessibility/Subnautica)
- [WHO: Headache disorders](https://www.who.int/news-room/fact-sheets/detail/headache-disorders)
- [Nature Reviews Neurology 2023 (migraine)](https://www.nature.com/articles/s41582-022-00763-1.pdf)
- [PubMed 36693999 (migraine meta-analysis)](https://pubmed.ncbi.nlm.nih.gov/36693999/)
- [Neuhauser & Lempert, PMC4069154 (vestibular vertigo)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4069154)
- [MEL Magazine (2012 motion sickness study)](https://melmagazine.com/?p=38706)
- [Iowa State Research (sex differences)](https://research.iastate.edu/?p=9493)
- [Pöhlmann et al. 2024 (gamers and cybersickness)](https://sabgla.github.io/ViajeroProject/assets/pdf/files/9681/P%C3%B6hlmann%20et%20al.%20-%202024%20-%20Is%20Video%20Gaming%20a%20Cure%20for%20Cybersickness%20Gamers%20E.pdf)
- [University of Waterloo (VR cybersickness)](https://uwaterloo.ca/news/media/researchers-explore-why-some-people-get-motion-sick-playing)
- [CD PROJEKT RED support: centre dot](https://support.cdprojektred.com/en/cyberpunk/pc/gameplay/issue/1661/jeobgeunseong)
- [EA forums: Veilguard motion sickness](https://forums.ea.com/discussions/dragon-age-the-veilguard-discussion-en/motion-sickness/5018929)
- [Steam: Crosshair X](https://store.steampowered.com/app/1366800)
- [CrossOver (GitHub)](https://github.com/lacymorrow/crossover)
- [Motion Stabilizer (SourceForge)](https://sourceforge.net/mirror/motion-stabilizer/)
- [Steam guide: UE Engine.ini post-processing](https://steamcommunity.com/app/1778820/discussions/0/4030223299344075345)
- [ReadShade: ReShade post effects](https://readshade.github.io/ReadShade/reshade/posteffects.html)
