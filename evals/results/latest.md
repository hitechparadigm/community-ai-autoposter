# Evaluation results

2026-12-14 · model `claude-sonnet-5-5` · prompts `9b735f9d` · 12/12 posts written · 0/1 bad sources held back · **0/13 passed every check** · 150 Claude calls · $2.24 ($0.187 per post)

| Check | Pass rate |
| --- | --- |
| facts | 100% |
| glossary | 100% |
| people | 100% |
| names_kept | 100% |
| language | 100% |
| form | 83% |
| reviewer | 92% |
| grounded | 100% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 4.08 |
| language | 3.92 |
| usefulness | 3.50 |
| headline | 3.17 |
| story | 3.25 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/3/4 |
| rcmp-deepfake | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ucc-mentorship | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| ircc-cuaet-pr | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | 4/4/4 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| quebec-museum | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| cra-ccb-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| health-canada-recall-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 3/4/4 |
| guard-wrong-source | ❌ guard: written | | | | | | | | |
| region-quebec-story | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | 4/4/3 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| headline-key-idea | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | 4/4/4 |

## Details

### min-wage-mb

**Манітоба підвищить мінімальну зарплату до 16,50 долара, бізнес просить більше часу**

Мінімальна зарплата в Манітобі зросте на 65 центів — до 16,50 долара за годину. Нова ставка почне діяти 1 жовтня, повідомив у вівторок уряд провінції.

Підвищення прив'язане до рівня інфляції в провінції. Цього вимагає закон, ухвалений 2023 року. За словами міністра праці Манітоби Деніела Моро (Daniel Moreau), мінімальну оплату отримують близько 40 000 працівників, здебільшого в роздрібній торгівлі та сфері харчових послуг.

«Родини досі відчувають, як дорожчають продукти й оренда житла, а це коригування тримає зарплати в крок із цінами», — сказав Моро на пресконференції у Вінніпезі.

Торгові палати Манітоби (Manitoba Chambers of Commerce) зазначили, що малий бізнес упорається зі змінами, але попросили владу в наступні роки повідомляти роботодавців заздалегідь. Багато членів палат, за їхніми словами, і так платять більше за мінімум, щоб залучати працівників.

Манітоба залишиться позаду Британської Колумбії за розміром мінімальної зарплати, але випередить Саскачеван. Роботодавці мають застосувати нову ставку до всіх відпрацьованих годин з 1 жовтня, зокрема для студентів і працівників на неповну ставку.

Judge: Accuracy: no problems found. All numbers, dates, names and attributions match the source.

Language problems:
- «повідомляти роботодавців» is wrong government. It should be «роботодавцям».
- «тримає зарплати в крок із цінами» is an awkward calque. «Крок у крок» or «в ногу з цінами» would be more natural.
- «платять більше за мінімум» is clumsy. «Більше за мінімальну» or «вище мінімуму» would be better.
- «Торгові палати Манітоби» is an odd rendering of the Chambers of Commerce. A more standard form is «Торгова палата Манітоби», or «торгово-промислова палата».
- «мінімальну оплату отримують» is slightly stilted.

Headline problems:
- It joins two ideas with a comma: the raise and the business request. The brief asks for one idea.
- It has no human angle or tension beyond that.
- The wording «просить більше часу» is vague, because it doesn't say that businesses want more notice.

Story and usefulness:
- The lede is a clean number, but it is a plain retelling of the announcement.
- The ending is a comparison with other provinces, not a look at what's next.
- The post doesn't say what the raise means for a full-time worker. The source gives no such figure, so it shouldn't be invented.

### rcmp-deepfake

**Жителі Метро Ванкувера втратили 2,3 млн доларів через романтичні шахрайства з дипфейками**

Канадська королівська кінна поліція (RCMP) попереджає мешканців агломерації Метро Ванкувер про романтичні шахрайства, у яких аферисти видають себе за реальних людей за допомогою згенерованого штучним інтелектом відео. Цього року 85 людей у регіоні повідомили, що втратили загалом 2,3 млн доларів.

Здебільшого шахрай знайомиться з жертвою в застосунку для знайомств або в соцмережах. Потім вони спілкуються в коротких відеодзвінках, де дипфейк робить вигадану особу переконливою.

«Дзвінки виглядають справжніми, і саме через це такі схеми так ефективно працюють», — каже сержантка Прія Сандху (Priya Sandhu) з відділу фінансових злочинів RCMP у Суррі. За її словами, коли довіру здобуто, з'являється прохання про гроші: лікування в екстреній ситуації, заблокований банківський рахунок або вигідне інвестування.

Поліція називає ознаки обману:
▪️ співрозмовник не може зустрітися наживо;
▪️ дзвінок раптово уривається, коли його просять повернути голову;
▪️ від вас вимагають криптовалюту або подарункові картки.

Тим, хто вже переказав гроші, радять негайно звернутися до банку та повідомити місцеву поліцію і Канадський антишахрайський центр (Canadian Anti-Fraud Centre).

Judge: Accuracy: "лікування в екстреній ситуації" for "a medical emergency" is slightly off, and "вигідне інвестування" adds "вигідне", which the source doesn't say (it says "an investment opportunity"). "Цього року" is fine. "Втратили 2,3 млн" in the headline matches the source, which says "reported losing", but a report isn't confirmed loss. Language: "аферисти" and "шахрай" are fine, but "дипфейк робить вигадану особу переконливою" is a bit clumsy. "Повернути голову" is fine. "Наживо" is OK. "Вимагають" is stronger than "request". Headline: it's 12 words, has a verb and no personal name, and is a plain summary. The editor wants the tension or stakes, such as people being deceived by a fake face on video calls. This one is accurate but a bit flat, and "RCMP" is missing from it. Story: the lede is the number, which is acceptable. The post is a faithful retelling with no what's-next beyond the advice. The Sandhu quote is partly paraphrased, and the "Що можна зробити" advice is only what the source gives. There is no note that the readers are Ukrainians in Canada. The ending is a list of advice, which is fine, but it adds nothing new for the audience.

### ucc-mentorship

**Конгрес українців Канади в Едмонтоні поєднає новоприбулих зі 120 наставниками**

Альбертська провінційна рада Конгресу українців Канади (Ukrainian Canadian Congress, КУК) запустила в Едмонтоні програму наставництва для українців, які приїхали до Канади за програмою CUAET. Новоприбулих поєднують зі 120 волонтерами-наставниками.

Координаторка програми Галина Мороз (Halyna Moroz) пояснює, чому вона потрібна. «Багато людей приїхали з сильними навичками, але не знають, як тут усе працює, а їм ніхто про це не каже, — каже вона. — Наставник заощаджує місяці спроб і помилок».

Більшість наставників — канадські українці, які працюють у кваліфікованих робітничих професіях, медицині та інженерії. Кожен зустрічається зі своїм підопічним щонайменше двічі на місяць упродовж півроку. Наставники допомагають шукати роботу, визнавати кваліфікацію, орендувати житло та заповнювати урядові форми.

Програму фінансує Prairie Bridges Foundation — приватний фонд із Калгарі. Він виділив на неї 250 тисяч доларів на два роки.

Заявки приймають і від новоприбулих, і від охочих стати наставниками — до 15 січня. Наступного року рада планує поширити програму на Калгарі, якщо вистачить коштів.

Judge: Headline: "Конгрес українців Канади в Едмонтоні" suggests the congress itself is in Edmonton (it is the Alberta provincial council's program). The future tense "поєднає" misstates a program that has already launched. It never says what the program is (mentorship) or who it is for (CUAET arrivals), and it is a procedural summary without a human angle.
Accuracy: "кваліфікованих робітничих професіях" adds "кваліфікованих"; the source says only "the trades". The English name in the KUK parenthesis and "(Halyna Moroz)" are not in the glossary form. The rest of the facts match.
Language: "пояснює… каже вона" is repetitive. "Заощаджує місяці спроб і помилок" is a slightly literal rendering. Otherwise natural.
Usefulness/story: the lede is a bare statement, and the quote comes before the program details. It never says where or how to apply, and gives no contact. The ending (Calgary expansion) is fine, but the deadline sits in the middle of the closing paragraph, and the post does not say why it matters to readers beyond the quote.

### ircc-cuaet-pr

**Українці, які приїхали за CUAET, зможуть подати на PR, але ліміт — 10 000**

Канада відкриє шлях до постійного резидентства (PR) для українців, які приїхали за програмою CUAET. Про це в четвер повідомило міністерство імміграції, біженців і громадянства Канади (IRCC). Прийом заявок почнеться 2 березня, а ліміт становитиме 10 000.

Щоб подати заявку, потрібні два пункти: щонайменше рік досвіду роботи на повну ставку в Канаді, здобутого після приїзду за програмою, і результат мовного тесту не нижче CLB 5 з англійської або NCLC 5 з французької.

У ту саму заявку можна включити членів родини, які перебувають у Канаді. Ті, хто подається за межами Квебеку, мають також планувати жити за його межами: ця провінція проводить власний відбір.

Конгрес українців Канади (КУК) привітав рішення, але вважає ліміт замалим. За даними організації, з 2022 року за CUAET до Канади приїхали понад 300 000 українців, і десятки тисяч із них досі мають тимчасовий статус.

Посібник для заявників і перелік документів міністерство опублікує за два тижні до відкриття програми.

Відкриті питання:
▪️ Що буде з тими, хто залишиться на тимчасовому статусі, якщо ліміт вичерпають?
▪️ Як заявки зараховуватимуть до ліміту?
▪️ Які варіанти мають ті, хто ще не відпрацював повний рік у Канаді або не досяг потрібного рівня мови?

Failed checks: form: title too long

Judge: Accuracy: the facts match the source. Minor slips: the headline says "ліміт — 10 000" without saying it is applications, and the body says "ліміт становитиме 10 000" the same way. The source says up to 10,000 applications, not people. "Пункти" is fine. Calling the 300,000 "українців" is fine.

Language: mostly natural. "Замалим" is acceptable but colloquial. The headline is clumsy: "зможуть подати на PR" is a calque-like colloquialism. "CUAET" is not described or glossed in the headline, and the glossary form "програма CUAET" is not used in the headline. The body's first mention reads "за програмою CUAET", which is fine. The body does not use "міністерство імміграції Канади" as the short form later, but that is minor.

Headline: it is a comma-joined two-part construction with a "але" twist. It is not a plain news statement and has a slightly teaser feel. It does follow the editor's note by carrying the tension (the cap), but it reads like a social-media post rather than a news desk headline. It also lacks a clear verb for the main event (IRCC opens a pathway), and PR and CUAET are unexplained.

Story: it is a correct retelling in source order. The lede is the procedural announcement rather than the number or the tension. The KУК reaction is paraphrased with no direct quote, which the source does not offer anyway. The ending is a block of "Відкриті питання" that goes beyond the source. These are questions, not invented facts, but they add speculation and padding. The article's real next step (the guide published two weeks before opening) is placed before the questions and does not close the piece. The post has no "what to do" list, which is fine.

### statcan-population

**Зростання населення Канади сповільнилося до 0,2 % через скорочення тимчасових резидентів**

Населення Канади в третьому кварталі зросло лише на 0,2 % — це найповільніше зростання для цього кварталу від 2020 року. Про це в середу повідомило Статистичне управління Канади (Statistics Canada). Станом на 1 жовтня в країні налічувалося 41,7 млн мешканців.

Приріст майже повністю забезпечили нові постійні резиденти — люди, які отримали постійне резидентство (PR). Кількість непостійних резидентів, до яких належать міжнародні студенти й тимчасові іноземні працівники, скоротилася на 65 тисяч.

Це сталося після обмежень на видачу дозволів на навчання та змін у програмах для тимчасових іноземних працівників, які федеральний уряд оголосив упродовж двох останніх років. В Оттаві заявляють, що хочуть зменшити частку тимчасових резидентів у населенні.

Економісти зазначають: повільніше зростання може послабити тиск на орендний ринок у великих містах. Водночас воно може поглибити нестачу працівників в охороні здоров'я та будівництві.

Серед провінцій найшвидше зросло населення Альберти — на 0,5 %. В Онтаріо та Британській Колумбії приріст не сягнув і 0,1 %.

Judge: Accuracy: "від 2020 року" is slightly loose for "slowest since 2020" (could be read as including 2020). The added gloss "люди, які отримали постійне резидентство (PR)" is fine, but the glossary item is woven in as a separate explanatory clause, not as a natural first mention. "Statistics Canada said Wednesday" is OK. "Ontario and BC grew less than 0.1%" is faithful. Language: "від 2020 року" is a slight calque of "since 2020" (better "з 2020 року" / "найповільніше з 2020 року"); "поглибити нестачу працівників" is acceptable; "Оттава" for the federal government is fine. Headline: neutral procedural summary; the editor's note wants the key tension or stakes (the fall in temporary residents, 65,000 fewer, as the cause), and the headline does not name the 65,000 or the people affected; it is 11 words, so the length is fine, but "через скорочення тимчасових резидентів" is vague and not human. Usefulness/story: a straight retelling in the source's order. The lede is a statistic with no people. It does not say why this matters to Ukrainians in Canada (many hold temporary status, such as CUAET holders or students), though inventing that would be unsupported. There is no what's-next ending (the post ends on a provincial detail). No quote. The fact that the growth came from permanent residents while the temporary population fell is the real story, and it is buried in the second paragraph.

### akwesasne-policing

**Поліція могавків Аквесасне отримає 12 млн доларів і спільні патрулі з OPP**

Рада могавків Аквесасне (Mohawk Council of Akwesasne) і Провінційна поліція Онтаріо (OPP) підписали п'ятирічну поліцейську угоду на 12 млн доларів. Про це рада повідомила в понеділок.

Поліцейська служба могавків Аквесасне (Akwesasne Mohawk Police Service) і OPP спільно патрулюватимуть річку та шосе поблизу громади. Вона розташована на перетині кордонів Онтаріо, Квебеку і штату Нью-Йорк.

Гроші підуть на нову поліцейську станцію на острові Корнвол (Cornwall Island) та на навчання восьми нових офіцерів.

Верховна вождиня Лора Бенедикт (Laura Benedict) заявила, що угода визнає поліцію могавків першою службою, яка реагує на виклики в громаді.

«Наші поліцейські знають ці води й ці родини. Це дає їм ресурси, щоб робити свою справу», — сказала вона.

В OPP повідомили, що спільні патрулі зосередяться на боротьбі з контрабандою, а влітку — на безпеці на воді.

Judge: Accuracy: the source says the council "said Monday" and the post is faithful, but "Вона розташована" follows the police-service sentence, so the antecedent is ambiguous. It reads as if the police service sits at the border crossing rather than the community. "Навчання восьми нових офіцерів" is fine. "Корнвол" is an acceptable transliteration, but the Ukrainian usage is unclear. "Розташована на перетині кордонів" is a loose rendering of "straddles the borders".
Language: mostly natural. "Першою службою, яка реагує на виклики" is slightly clumsy; "перші, хто реагує" would be more natural. "Поліція могавків Аквесасне" is okay. The glossary names are used correctly.
Headline: plain and a good length at 11 words, with a clear subject and verb. However, "отримає" shifts the subject. The $12M is for the council and the police service, and the headline gives no context for Akwesasne. It is a procedural summary, and the editor's note asks for the key idea or stakes. It names no private person, which is correct.
Usefulness and story: the lede is a procedural retelling (who signed what). It does not say why it matters to Ukrainian readers in Canada, and it does not say what comes next, such as timelines for the station or the officers. The quote is placed well. The ending is the OPP's focus statement, which is acceptable but not forward-looking. A good newsroom would lead with the community-run first-responder angle or the joint patrols and smuggling focus. This is a correct retelling but not a strong story.

### quebec-museum

**Музей сучасного мистецтва в Монреалі відчиняється після ремонту за 40 млн доларів**

Музей сучасного мистецтва Монреаля (Musée d'art contemporain de Montréal) у суботу знову відчинить двері для відвідувачів. Першою після ремонту тут покажуть виставку художниці з Харкова Катерини Лисенко (Kateryna Lysenko).

Реконструкція будівлі на Place des Arts тривала чотири роки й коштувала 40 млн доларів.

Лисенко народилася в Харкові, а з 1998 року живе в Монреалі. Огляд її творчості охоплює 60 робіт. Серед них — серія великих полотен, які вона написала після поїздки до Харкова 2023 року.

«Я хотіла, щоб люди побачили Харків як місто світла, студентів і музики, а не лише як місце з випусків новин», — сказала художниця на передпоказі у четвер.

Після ремонту в музею додалося 2000 квадратних метрів виставкових площ. З'явилися новий вхід з боку вулиці Сент-Катрін (Sainte-Catherine) і безкоштовна публічна тераса.

Першої неділі кожного місяця вхід до музею буде безкоштовним. Виставка Лисенко триватиме до 12 квітня.

Judge: Accuracy: "$40 million" rendered as "40 млн доларів" (fine); the source says "reopens on Saturday", and "Першою після ремонту тут покажуть виставку" is a fair paraphrase of "opening exhibition". "Хотіла/ сказала" fine. Minor: "$" is Canadian, not specified, and the post doesn't say so. Headline is a neutral procedural summary with a weak verb ("відчиняється"); no human angle (the editorial notes ask for the key idea, e.g. the Kharkiv-born artist's show), doesn't mention that it's free on first Sundays or the Ukrainian link. Does not name the person, which is correct. The headline is also slightly vague about "after renovation" and which museum is being referred to. Story: the lede is the reopening and the Ukrainian angle comes only in the second paragraph; the text is a correct retelling, but the order is loose: the practical details (new space, entrance, terrace, free Sundays) come after the quote and are not prioritised; the ending is a list of facts, not a clear "what's next" for readers. Language: mostly natural; "відчиняється", "ремонт" for a 4-year major renovation (better "реконструкція"), "виставкових площ" and "у музею додалося" are slightly clumsy; "з випусків новин" slightly differs from "on the news".

### cra-ccb-tips

**Агенція доходів Канади припинить допомогу на дітей без декларації до 30 квітня**

Агенція доходів Канади (CRA) попереджає: сім'ї, які не подадуть податкову декларацію до 30 квітня, у липні перестануть отримувати канадську допомогу на дітей (CCB). Це стосується й тих, хто торік не мав доходу.

Допомогу щороку в липні перераховують на підставі чистого доходу сім'ї за попередній рік. Якщо в CRA немає декларації обох батьків, виплати зупиняють, доки її не подадуть і не опрацюють. Максимальна допомога на дитину віком до шести років нині становить 8157 доларів на рік.

Безплатно подати декларацію можна через громадські волонтерські податкові клініки. Вони допомагають людям з невисоким доходом.

Ті, хто ще не оформив CCB, можуть подати заявку через особистий кабінет CRA My Account після отримання номера соціального страхування (SIN). Є й поштовий варіант: форма RC66 разом із формою RC66SCH, де запитують про статус резидента та доходи за межами Канади.

Що можна зробити:
• Подайте декларацію до 30 квітня, навіть якщо торік не мали доходу, і перевірте, що її подав також другий з батьків.
• Ще не оформили CCB? Щойно отримаєте SIN, подайте заявку в особистому кабінеті CRA My Account.
• Подаєте заявку поштою — додайте до форми RC66 форму RC66SCH: у ній вказують статус резидента та доходи за межами Канади.
• Якщо дохід невисокий, зверніться до громадської волонтерської податкової клініки — там допоможуть подати декларацію безкоштовно.

Judge: Headline: ambiguous word order ("припинить допомогу без декларації до 30 квітня" can be read as the agency stopping aid without a return, or as a deadline). It also states a flat "припинить" although payments stop only if no return is filed, and in July. It is exactly 12 words, neutral and has no person's name, but it is a procedural summary and doesn't carry the stakes the editors want (no mention of July, who is affected, or the no-income case). Accuracy: the source frames the application part as being for newcomers, but the post says "ті, хто ще не оформив CCB", which loosens that. The 2026 return year is dropped. Everything else matches: 8157, April 30, RC66/RC66SCH, SIN, volunteer clinics. Glossary names are used correctly. Language: mostly natural and clean; "ті, хто ще не оформив CCB" is slightly bureaucratic, and the register is dry. Usefulness/story: the lede is acceptable (deadline plus consequence), but the "Що можна зробити" list repeats nearly every sentence of the body (RC66/RC66SCH explained twice, clinics twice, SIN twice), which is padding. The $8,157 maximum is placed awkwardly in the middle of the paragraph on recalculation and is not tied to the stakes. The ending is a repetitive list rather than what happens next, and there is no quote or source attribution beyond CRA. Only the advice to check that the second parent filed is an addition, and it is safe and reasonable.

### health-canada-recall-tips

**Батькам радять не годувати немовлят сумішшю Maple Meadow через можливу бактерію Cronobacter**

Міністерство охорони здоров'я Канади (Health Canada) закликає батьків припинити користуватися трьома партіями сухої дитячої суміші Maple Meadow. Вона може бути заражена бактерією Cronobacter.

Йдеться про банки по 800 грамів, на яких указано дату «краще спожити до» в червні 2027 року. Їх продавали в продуктових магазинах і аптеках по всій країні. Номери партій надруковано на дні кожної банки. Про випадки захворювання не повідомляли.

Інфекції, спричинені Cronobacter, трапляються рідко, але можуть бути небезпечними для новонароджених, передусім для недоношених дітей і тих, хто має ослаблений імунітет. Ознаки інфекції — гарячка, відмова від їжі, незвичний плач і сильна млявість.

Годувати дитину такою сумішшю не можна. Банку варто повернути в магазин, де її купили, і отримати гроші назад. Якщо після такої суміші в дитини з'явилися симптоми, негайно зверніться до лікаря або зателефонуйте на номер 811.

Що можна зробити:
• Огляньте банки Maple Meadow удома: подивіться на розмір, дату «краще спожити до» й номер партії на дні. Перевірте й запаси в тих, хто доглядає за дитиною.
• Відкладіть банки з цих партій окремо від інших продуктів, щоб їх випадково не використали, і віднесіть до магазину.
• Якщо дитина вже пила таку суміш, стежте за її самопочуттям і за перших ознак хвороби телефонуйте лікарю або на 811.
• Якщо потрібна інша суміш, не готуйте її самі й не розводьте більше, ніж указано на упаковці. Порадьтеся з лікарем або фармацевтом.

Judge: Accuracy: the body is faithful, but the "Що можна зробити" list adds unsupported specifics and a possibly misleading claim. "Перевірте й запаси в тих, хто доглядає за дитиною" is an addition. "не розводьте більше, ніж указано" is general advice not in the source. Minor: "по всій країні" is fine; "Про випадки захворювання не повідомляли" is slightly off from "No illnesses have been reported", where the present-perfect sense is better. The source says to call a doctor or 811 if symptoms appear after formula, and the post's "після такої суміші" is OK. "Годувати дитину такою сумішшю не можна" is a stronger wording than the source's "should not".

Language: mostly natural. "Ознаки інфекції" and "користуватися партіями" are slightly clumsy. "Краще спожити до" is acceptable. "Вона може бути заражена" is a little awkward for a product. "Відкладіть банки з цих партій" is fine, but the post never gives the lot codes, so the "Огляньте… номер партії" advice is vague.

Usefulness: clear and useful, but the list partly repeats the body. It does not say that the lot codes are not given in the post and does not point readers to where to find them (the source doesn't give this either). Padding and repetition are present.

Headline: it is a neutral procedural summary, and the editors want the stakes. It is 13 words by count (Батькам радять не годувати немовлят сумішшю Maple Meadow через можливу бактерію Cronobacter), which exceeds the 12-word limit. It does not describe Maple Meadow, though "сумішшю" gives enough context. It says "радять" while the source is a recall.

Story: the lede is a procedural retelling led by the agency rather than by the stakes for babies or the recall. It is a correct retelling without a strong lede or anything on what happens next. The ending is a list of tips rather than what's next. The glossary form is used correctly, but "Health Canada" appears in the lede as the agency name, which is fine.

### region-quebec-story

**Суд Квебеку підтвердив ліміт на нові дитсадки, хоч у черзі 33 000 дітей**

Апеляційний суд Квебеку (Quebec Court of Appeal) підтримав правило, за яким провінція видає не більше 2000 нових дозволів на відкриття субсидованих дитячих садків на рік. Троє суддів ухвалили рішення одноголосно (3:0) у четвер. Суд визнав, що провінція має право сама планувати розвиток мережі.

Правило оскаржила коаліція батьківських організацій. Вона стверджує, що ліміт несправедливий щодо новоприбулих сімей: саме вони, за її словами, частіше опиняються в списках очікування.

За даними міністерства у справах сім'ї Квебеку (Families Ministry), у черзі на місце в дитсадку перебувають близько 33 000 дітей.

Адвокат коаліції Марк-Андре Трамбле (Marc-André Tremblay) каже, що його клієнти розглядають можливість оскаржити рішення у Верховному суді Канади. На це є 60 днів.

Відкриті питання:
▪️ Чи звернеться коаліція до Верховного суду Канади?
▪️ Як ліміт позначиться на новоприбулих родинах на практиці?

Failed checks: form: title too long

Judge: Accuracy: "хоч у черзі 33 000 дітей" in the headline frames the cap and the waiting list as causally linked, which the source does not say. The "Відкриті питання" section is padding and partly speculative. The body says "Троє суддів ухвалили рішення" and "ухвалили рішення одноголосно (3:0)", which is fine, but "На це є 60 днів" drops the context that the deadline applies to an Supreme Court appeal. Language: mostly natural; "ліміт позначиться" and "у черзі на місце" are slightly clumsy, and "Квебек" gets inconsistent English parentheticals (e.g. "Quebec Court of Appeal", "Families Ministry") that clutter the text. Headline: reads like a neutral procedural summary with a contrast the source did not draw ("хоч"). It names no stakes for newcomer families, which was the human angle the editor asked for. It is within 12 words and has no private name. Story: the lede is the court ruling, not the human or newcomer stakes. There is no quote. The ending is a list of questions rather than a clear "what's next". The 60-day deadline is mentioned but is not placed at the end as the next step. The post is a correct retelling, but an editor would not run it as is. The Supreme Court of Canada glossary name is used correctly.

### whole-story

**Скорочення гранту: у Вінніпезі закриють вечірні курси англійської для людей з роботою**

Агенція Prairie Welcome Centre, яка допомагає новоприбулим у Вінніпезі, закриває вечірні курси англійської 31 березня.

Грант агенції цього року зменшився на 18 %. Причина — зміна в розподілі федеральних коштів на підтримку новоприбулих. Денні курси та семінари з пошуку роботи тривають.

Вечірні заняття відвідували переважно ті, хто вдень працює. Виконавча директорка агенції Лена Гарт (Lena Hart) каже: «Це студенти, які мають по дві роботи й дітей удома. Саме їх ми втратимо».

Торік агенція допомагала близько 2400 новоприбулим. Приблизно 1100 із них приїхали з України за програмою CUAET, і близько 300 з цих українців ходять на вечірні курси.

Студенти можуть перейти на онлайн-курс, який проводить провінція, або попроситися до списку очікування на денні курси. Реєстрація на онлайн-курс відкривається 3 березня, заняття починаються 7 квітня.

Judge: Facts, numbers and dates all match the source, and CUAET is given as the glossary requires. Headline: it has a colon structure, and the first part has no verb. "для людей з роботою" is vague and clumsy. It leaves out the Ukrainian angle (about 300 CUAET arrivals attend evening classes), and it doesn't say that the people losing the classes are working parents. Story: the lede is a procedural summary (agency closes classes, grant cut). It doesn't open with the human stakes or the roughly 300 Ukrainians affected, and that figure comes late. The quote is good, but the order could be tighter. The ending does give next steps (registration on March 3, classes on April 7). Language: mostly natural. "попроситися до списку очікування" is slightly awkward, and "Причина — зміна в розподілі" is a bit clipped.

### headline-key-idea

**Не всі власники землі раді 2000 доларів від компанії, що планує залізницю**

Федеральна компанія Northline, створена, щоб спланувати й збудувати пасажирську залізницю Оуен-Саунд (Owen Sound) — Торонто, надсилає власникам землі в окрузі Грей (Grey County) нові листи. Вона просить пустити геодезистів на ділянки й пропонує за доступ 2000 доларів. Польові дослідження, пояснюють у компанії, потрібні для вибору маршруту.

Група місцевих жителів Stop the Northline Route, яка виступає проти проєкту, стверджує, що деяким власникам пропонували до 8000 доларів.

Серед тих, хто ще не підписав згоди, — Рут Кімбол (Ruth Kimball), що господарює поблизу Маркдейла (Markdale). «Мені не потрібні ваші 2000 доларів. Ця ферма в моїй родині вже 110 років», — каже Кімбол.

У Northline наголошують: власники можуть відмовитися, а без письмового дозволу обстежень не проводитимуть. З питаннями можна звернутися до земельного офісу компанії.

Що можна зробити:
• Перш ніж підписувати дозвіл, уважно прочитайте всі умови; за потреби порадьтеся з юристом.
• Підготуйте запитання до земельного офісу Northline — про строки, обсяг робіт і відшкодування шкоди — та занотуйте відповіді.
• Якщо не хочете пускати геодезистів, повідомте про це компанію письмово й залишіть собі копію.
• Зберігайте листи й записуйте, хто і коли з вами зв'язувався щодо доступу до землі.

Failed checks: reviewer: Заголовок не передає головної ідеї: це розпливчасте «Не всі… раді», без згадки про відмову власників і про Northline. Читач, який бачить лише заголовок, не розуміє, про яку компанію, яку залізницю і який округ ідеться. До того ж у ньому підрядне речення «що планує залізницю». Варто назвати суб'єкта (Northline, власники землі в окрузі Грей) і суть: власники відмовляються, хоча компанія пропонує 2000 доларів за доступ для обстежень. Приватне ім'я Кімбол у заголовок не виносити, але цитату можна подати, якщо вказати, хто її автор.

Judge: Accuracy: "до 8000" vs source "as much as $8,000" is fine. The post says Northline "надсилає" letters and "просить пустити геодезистів" - OK. "Господарює поблизу Маркдейла" OK. The "Що можна зробити" list is generic and safe, but "відшкодування шкоди" and "повідомте письмово" are advice beyond the source (acceptable as general advice); the list is somewhat long and partly repetitive. The source does not say who is "земельний офіс" contact details - not invented. Minor: Northline described as "федеральна компанія" - fine. Headline: "Не всі власники... раді" is weak, understated and vague. It does not say that owners are refusing and does not clearly name or describe the company (describes it only as "компанія, що планує залізницю", with no Owen Sound-Toronto or Grey County context). It is also a litotes-like phrase. It could be stronger, e.g. "Фермери округу Грей відмовляються від 2000 доларів за доступ до землі для залізниці". Language is mostly natural; "господарює" is ok; "наголошують" fine; "стверджує" fine. Story: the lede is a procedural summary rather than opening with the human reaction/quote; Kimball's quote is placed third rather than leading. Ending is the company's statement and a to-do list, not really what's next. The "Не всі..." framing underplays the tension.

