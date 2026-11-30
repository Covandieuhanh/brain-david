---
description: "Từ vựng tên máy đọc (quy trình đặt tên và đổi tên, mã A11): mọi từ được phép dùng trong tên file, thư mục, script, tên script tạo ra, tên trên Drive, mã quy trình, mã bước, lệnh và cờ dòng lệnh; bộ kiểm hai lớp ngôn ngữ chặn từ chưa có ở đây."
---

# Từ vựng tên máy đọc

Một nguồn duy nhất cho các từ dùng trong **lớp máy đọc** (luật ở [AGENTS.md](../AGENTS.md) mục "Giữ bộ não luôn mới", quy trình ở lá A11
[automation/rename/README.md](../automation/rename/README.md)). Bộ kiểm `automation/check-two-layer-language.py` tách mọi tên mới thành từng từ
(theo dấu gạch nối, gạch dưới, dấu chấm) và chặn từ chưa có trong danh sách dưới.

Thêm từ mới: chỉ thêm khi đó là **từ tiếng Anh chuẩn, viết đủ chữ** (hoặc thuật ngữ kỹ thuật, tên riêng, đuôi tệp đã thông dụng: `json`, `ffmpeg`,
`remotion`, `youtube`), trong cùng lần đổi đặt tên đó. Từ tiếng Việt không dấu không bao giờ được thêm vào; tên đổi từ tên cũ thì thêm dòng ở
[bảng đổi tên](rename-table.md). Không được tự chế từ viết tắt (`cfg`, `tmp-x`, `hl`): dùng từ đủ (`configuration` hay `config` theo thói quen chung của công cụ, `highlight`).

Không thuộc danh sách này (giữ nguyên, không kiểm): tên tập sau tiền tố `episode-`, `preview-`, `highlight-`, ghi nhớ sau tiền tố `device-` (nội dung
của David); số, ngày. Tên tệp trong tài liệu tham khảo và nghiên cứu (`references/`, `research/`) vẫn theo từ vựng; chỉ câu văn trích nguồn bên ngoài bên trong không kiểm.

```text
005s
16k
a abbreviations abort acceptance account accounts act action add added additions additive adjust aesthetics after agents ai alert ali all allow alter always an analysis analyze and answer answers app apparatus application applies apply appointments approval approve approved aprilynne ar architecture archive archived area areas arrows ask asset assets assign assigned assignment at attach attributes audio audit authority automation autorun autostash avoid axis
b1 b6 b7 b8 back background backup balancing bank bar bare base basic before beside big blob block blocks blur body bot bottom box brain branch brand break bright broken browser build bundle business button by byte
cached calculator call calm camera candidates canvas caption captions capture card cards career cases catalog catalogs catch categories ccl cell centered chain change changelog channel channels chapter chapters check checklist checkpoint checks children chill choice choose chosen chrome chunk chunks circle clarity classify claude clean cleaned cleanup clear climbing clip clips close code codex coefficients collect collection color column columns combine command commands common company comparison competence complete components config confirm conflict consecutive contact contacts content contents continue continuous control convention conventions converge conversations copilot copyright corner correct count cover coverage covering create credits crop cross css cuong curriculum custom cut cuts cycle
d daily dark data date david davids day days decision deck delegated delete deliver deliverables delivery depends depth design details detect development device devices diagnosis diagonal diagram diff digest dir direction directions disconnected display distribution do document documents docx doing done double downloads draft draw drive dry duplicates duration
easy eating edit edited editing edits effect effects eight element emphasis emphasized encoding end ending ensure entry env envelope environment episode error errors event every evidence example excess exclude execute exercises existing expense experts expired explore export
face facebook faces facts fake fancy fast feature feedback feeling few file files filmed filter filtered final finance find fingerprint fingerprints first fit fix fixed flash flow fly focus folder folders font fonts footage for force form format forward four frame frames framing free fresh from full fund funnel
gate gathering gemini generation git github gitignore global glossary goals grade graphics greeting grid group groups guide guidelines
habits hallucinated handoff handover hard haruku has have head health heartbeat heartfelt height help hieu highlight highlights history hold hook hooks horizontal host hours how html huynh hyperframes
i icon icons id idea ideas identity if illustration image images import imported improve improvement in inbox independence index input install installed instructions interface interpretation interrupted interviews into intro introduction is italic
joseph jpg js json jsx jump just
keep keeps key keyword keywords kie kind kinds kit knowledge
label labels lan language large last latin layer layers layout leading leaf lean learn learning leaves left legal length lesson lessons library license lift light limit line lines link links list listen lively load local location lock locks lofi log login logo logs long loudness
mac machine magentx main management map maps mark masking match materials md me measure media meditation memory merged message messages metadata metaphysics metrics migrate milestone milestones mini missed mjs mode model models modify mods modules montage motion mountain mp3 multi multichannel multiple music my
name names naming natural near need needs new nguyen nightly no none normalize north not note notebook notes notion number numpy nut
of official offline offset old on one oneline only open opened opening openverse operating operations optional options or original other others out output outputs over overlap overlay override overrides overview own
p package packaged packages packaging page pages pain panel part passed path pdf pending people per permission perms person personal phonetic place plan playfair playwright plugin podcast podcasts points porcelain port portability position post posted posting posts pptx practice prepared presentation preview principles print private probe procedure process processing production productize products profile profiles progress project projects promotion prompt prompts proposal propose protect protection publishing pull push py pyannote python
quality question questions queue queued quick quicklook quiet quiz quote
raw reached read readme ready reason rebase receive received recognition reconnected record recorded redo reduced reductions ref reference references reframe refresh register reminded reminder reminders remote remotion remove rename render rendering repeat replied replies reply repo report repository republish request required requirements rerender research resend resources restarted restated restructure result results resume retrieval retry reveal reverse review rewrite right ring roadmap role root rotate round row rule rules run running runs
safe safety sales sample samples sandbox sang save scan scenario scene scenes schedule scope screen screening screenshot scripts scroll search secretary secrets seen seg segment segments select selection self send sentence sentences sequence server session sessions set sets setting settings setup sh shared sheet shift short shot shots show side sides sightseeing signals signs silence silences simulate since single size skill skills skip skipped slide small social soft solutions solved sop sort sound source sources space speaker speakers specification speech speed split spot spotlight spreadsheet square src stage stale stamp stamps standalone standard standardize standards star start started state status steps stills sting stitch stop storage store storytelling strategy strip striving study style styles subject suggestions summary survey swift sync system
table tag tail talking tap target task tasks taste team teaser technical technology telegram template temporary test tests text theme thinking this thread three threshold thresholds through thumbnail ticket tickets tier timeline timestamp timestamps timezone ting title to tokens toolkit tools top tracing track trainer training transcribe transcript transcription transfer transition travel tree trial trim trust truth ts tsconfig tsx turns two txt type typed types
unclear understand uniqueness unreadable untracked up upgrade upgrades upload url urlencode usage user
venv verbatim verification verify version versions versus vertical via video videos vietnam vietnamese view viewer viewers visual visuals vlog vlogs vocals voice
wait waiting warnings watch watchdog wav weekly what when whisper white why width window wipe with without woff2 word wording words work workflows working workspace world write writing wrong
yml yourself youtube
zone
```
