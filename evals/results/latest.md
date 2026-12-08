# Evaluation results

2026-12-08 · model `claude-sonnet-5-5` · prompts `df06eeb7` · 12/12 posts written · 1/1 bad sources held back · **2/13 passed every check** · 140 Claude calls · $1.96 ($0.163 per post)

| Check | Pass rate |
| --- | --- |
| facts | 100% |
| glossary | 83% |
| people | 92% |
| names_kept | 100% |
| language | 100% |
| form | 92% |
| reviewer | 83% |
| grounded | 92% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 3.75 |
| language | 4.00 |
| usefulness | 3.50 |
| headline | 3.08 |
| story | 3.25 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| rcmp-deepfake | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | 4/4/4 |
| ucc-mentorship | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ircc-cuaet-pr | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | 4/4/3 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 3/4/3 |
| quebec-museum | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| cra-ccb-tips | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| health-canada-recall-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| guard-wrong-source | ✅ guard: held back | | | | | | | | |
| region-quebec-story | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | 4/4/3 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| headline-key-idea | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 2/4/4 |

## Details

### min-wage-mb

**Мінімалка в Манітобі зросте на 65 центів, а бізнес просить більше часу**

Мінімальна зарплата в Манітобі зросте на 65 центів — до 16,50 долара за годину. Нова ставка почне діяти 1 жовтня, уряд провінції оголосив про це у вівторок.

Підвищення прив'язане до рівня інфляції в провінції, як цього вимагає закон, ухвалений 2023 року. За словами міністра праці Манітоби Деніела Моро (Daniel Moreau), мінімальну оплату отримують близько 40 тисяч працівників, здебільшого в роздрібній торгівлі та у сфері харчових послуг.

«Родини й досі відчувають, скільки коштують продукти та оренда житла. Таке коригування тримає зарплати в такт із цінами», — сказав Моро на пресконференції у Вінніпегу.

Торгові палати Манітоби (Manitoba Chambers of Commerce) зазначили, що малий бізнес візьме ці витрати на себе, але попросили владу повідомляти про зміни завчасніше. Багато членів палат і так платять більше за мінімум, щоб залучити працівників.

Ставка в Манітобі залишається нижчою, ніж у Британській Колумбії, але вищою, ніж у Саскачевані.

З 1 жовтня роботодавці мають оплачувати за новою ставкою всі відпрацьовані години, зокрема студентам і працівникам на неповну ставку.

Judge: Accuracy: the headline says business asks for "more time", which is close to the source (more notice in future years), but "просить більше часу" is slightly vague. The body says "Торгові палати" and "члени палат", although the source names one group, the Manitoba Chambers of Commerce, which is a minor distortion of the name. The phrase "візьме ці витрати на себе" is OK. Language: "мінімальну оплату" and "платять більше за мінімум" are slightly awkward, and "Торгові палати Манітоби" is a questionable rendering of the name. "Працівникам на неповну ставку" is acceptable, but "з неповною зайнятістю" would be more natural. Headline: it is a flat procedural summary with the 65-cent figure. It does not give the new rate or the human stake, such as 40,000 workers, and "бізнес просить більше часу" is a weak tension. Story: the lede is a standard announcement, not led by people or impact. The quote is good, but the ending is a practical employer note and not a look ahead. The post gives no clear "what's next" and does not say why it matters to Ukrainians in Canada. Source details are otherwise preserved.

### rcmp-deepfake

**Через дипфейк-романси 85 мешканців Метро-Ванкувера повідомили про втрати 2,3 млн доларів**

85 мешканців Метро-Ванкувера цьогоріч повідомили, що втратили через любовні шахрайства загалом 2,3 млн доларів. Шахраї видавали себе за реальних людей за допомогою відео, створеного штучним інтелектом, попередила поліція RCMP.

У більшості випадків шахрай знайомиться з жертвою в застосунку для побачень або в соцмережах. Потім вони спілкуються короткими відеодзвінками, під час яких підроблені обличчя та голос (дипфейк) роблять вигадану особу переконливою.

Щойно жертва починає довіряти, шахрай просить грошей. Причини називає різні: термінове лікування, заблокований банківський рахунок або інвестиційна пропозиція.

«Дзвінки виглядають справжніми, і саме тому такі шахрайства дуже ефективні», — зазначає сержант Пріа Сандху (Priya Sandhu) з відділу фінансових злочинів RCMP у Сурреї (Surrey).

Поліція називає ознаки, на які варто зважати:
▪️ співрозмовник не може зустрітися наживо;
▪️ дзвінок раптово обривається, коли просять повернути голову;
▪️ просять криптовалюту або подарункові картки.

Якщо ви вже надіслали гроші, негайно зв'яжіться з банком. Також повідомте місцеву поліцію та Канадський антишахрайський центр (Canadian Anti-Fraud Centre).

Failed checks: glossary: not used: Канадська королівська кінна поліція (RCMP); reviewer: Немає в джерелі: RCMP stands for Royal Canadian Mounted Police (name expansion used in the draft, not stated in the source); grounded: 1 of 12 facts not found in the source

Judge: 1) Glossary violation: RCMP is introduced as "поліція RCMP" instead of "Канадська королівська кінна поліція (RCMP)" on first mention; this must be fixed. 2) Name transliteration: "Пріа" is wrong, should be "Прія" for Priya. 3) Headline is a correct but flat summary of numbers. "Дипфейк-романси" is an awkward coinage. It does not say that video calls look real, which is the human hook, and it does not mention the RCMP. 4) The lede is just the statistics and is not a strong human or tension opening. The best quote ("calls look real") is placed in the middle. 5) The ending is a to-do list rather than what's next, though the advice matches the source and invents nothing. 6) Minor: "Канадський антишахрайський центр" is acceptable, and "зважати" is slightly stiff.

### ucc-mentorship

**120 наставників в Едмонтоні заощадять новоприбулим з CUAET місяці спроб і помилок**

В Едмонтоні 120 волонтерів допомагатимуть українцям, які приїхали до Канади за програмою CUAET. Наставницьку програму запустила Провінційна рада Альберти Конгресу українців Канади (КУК).

Координаторка програми Галина Мороз каже: «Багато людей приїхали з сильними навичками, але не знають, як тут усе працює, а їм ніхто цього не пояснює». За її словами, наставник заощаджує місяці спроб і помилок.

Більшість наставників — українці Канади, які працюють у робітничих професіях, медицині та інженерії. Кожен зустрічається зі своїм підопічним щонайменше двічі на місяць упродовж пів року. Наставники допомагають шукати роботу, визнавати кваліфікацію, орендувати житло та заповнювати урядові форми.

Програму фінансує приватний фонд Prairie Bridges Foundation із Калгарі. Він виділив на неї 250 тисяч доларів на два роки.

Заявки приймають до 15 січня — і від новоприбулих, і від охочих стати наставниками. Наступного року, якщо вистачить коштів, у КУК планують запустити таку саму програму в Калгарі.

Failed checks: people: no original name in brackets: Halyna Moroz

Judge: Facts, numbers, dates and glossary names match the source. Problems:
- Headline presents the coordinator's claim ("a mentor saves months of trial and error") as a certain fact ("заощадять"). This slightly overstates what the source supports.
- Headline leaves CUAET bare and undescribed. It is also a fairly flat summary of the program, not the human tension (skilled people who don't know how things work here).
- "урядові форми" is a slightly calque-like phrase; "урядові анкети" or "документи" would read more naturally. "робітничих професіях" is an imprecise rendering of "trades".
- The lede is only a number and a statement. The strong quote comes second, and it is then repeated as a paraphrase in the next sentence ("За її словами, наставник заощаджує місяці..."), which is padding.
- Nothing is said about how to apply. The source gives no details, so this is acceptable, but it limits usefulness.

### ircc-cuaet-pr

**Канада відкрила українцям шлях до PR, але прийме лише 10 000 заявок**

Канада відкриє новий шлях до постійного резидентства (PR) для українців, які приїхали за програмою CUAET. Заявки прийматимуть із 2 березня, але не більше 10 000.

Про це в четвер повідомило міністерство імміграції, біженців і громадянства Канади (IRCC). Подати заявку зможуть ті, хто після приїзду за CUAET пропрацював у Канаді щонайменше рік на повну ставку. Потрібен і мовний тест: не нижче ніж CLB 5 з англійської або NCLC 5 з французької.

Членів родини, які перебувають у Канаді, можна включити в ту саму заявку. Заявники поза Квебеком мають також планувати жити поза межами провінції: Квебек відбирає іммігрантів самостійно.

Конгрес українців Канади (КУК) привітав це рішення, але вважає ліміт замалим. За даними організації, з 2022 року за CUAET приїхали понад 300 000 українців, а десятки тисяч із них і далі мають тимчасовий статус.

Посібник щодо подання заявки та перелік потрібних документів міністерство імміграції опублікує за два тижні до відкриття.

Відкриті питання:
▪️ Що робити тим, хто не має року роботи на повну ставку чи потрібного результату мовного тесту або не встигне до досягнення ліміту?
▪️ Які документи підтвердять досвід роботи і чи вистачить часу їх зібрати?

Failed checks: reviewer: Заголовок каже «Канада відкрила шлях», ніби заявки вже приймають. За джерелом і за самим текстом, шлях лише відкриють 2 березня, а про це оголосили в четвер. Потрібне майбутнє або «оголосила», наприклад: «Канада відкриє українцям шлях до PR, але прийме лише 10 000 заявок».

Judge: Accuracy: the facts match the source (March 2, 10,000 cap, 1 year full-time, CLB/NCLC 5, family, Quebec, UCC, 300,000, guide two weeks before). Minor issues: the headline says "Канада відкрила" (past tense) although the pathway only opens March 2, and it says Canada "will accept only 10,000 applications" — "лише" is the UCC's framing, not the source's neutral fact. "Прийме лише" is slightly loaded. The line "Квебек відбирає іммігрантів самостійно" is okay. The second paragraph's "в четвер" is fine.

Language: mostly natural. "Планувати жити поза межами провінції" is a bit clumsy, and "до досягнення ліміту" is bureaucratic. "Конгрес українців Канади" and other glossary names are correct, though "PR" is introduced in the headline before the glossary form appears in the body; the headline also leaves CUAET out and uses the bare "PR".

Usefulness: clear, but the "Відкриті питання" section is not a what-to-do list; it is speculation that the source doesn't support (e.g., "не встигне до досягнення ліміту", "чи вистачить часу"). It adds no concrete help. There is no actual advice such as checking the guide when published.

Headline: 11 words, correct and shows the tension (cap), but it is not about people, and the tense is wrong (opens, not opened). Better: "Українцям з CUAET відкривають шлях до PR, але місць лише 10 000".

Story: the lede is a correct retelling but is procedural, not led by the numbers gap (10,000 places vs. 300,000 arrivals), which is the real tension. The UCC reaction is buried near the end and paraphrased, not quoted. It ends with open questions rather than what's next (the guide, March 2), which would be a stronger ending.

### statcan-population

**Населення Канади майже не зросло: тимчасових резидентів поменшало на 65 тисяч**

У третьому кварталі населення Канади зросло лише на 0,2 % — це найповільніше зростання для цього періоду з 2020 року. Про це в середу повідомило Статистичне управління Канади (Statistics Canada). Станом на 1 жовтня в країні налічувалося 41,7 млн людей.

Приріст майже повністю забезпечили нові постійні резиденти — люди, які отримали постійне резидентство (PR). Кількість непостійних резидентів, до яких належать міжнародні студенти й тимчасові іноземні працівники, натомість скоротилася на 65 тисяч.

Це сталося після обмежень на видачу дозволів на навчання та змін у програмах тимчасової праці, які федеральний уряд оголосив упродовж останніх двох років. В Оттаві кажуть, що хочуть зменшити частку тимчасових резидентів у населенні.

Економісти зазначають: повільніше зростання послабить тиск на ціни оренди у великих містах. Водночас воно може загострити брак працівників у медицині та будівництві.

Найшвидше серед провінцій зростала Альберта — на 0,5 %. В Онтаріо та Британській Колумбії населення збільшилося менш ніж на 0,1 %.

Judge: Accuracy: facts and numbers match the source. The headline's "майже не зросло" (almost didn't grow) slightly overstates a 0.2% rise; the source says it was the slowest for that period since 2020. Language: mostly clean; "поменшало" is a bit colloquial for a headline, and "В Оттаві кажуть" is acceptable. The PR gloss is woven in correctly. Headline: it is a correct but flat summary of the figures. It does not bring out the tension (fewer temporary residents against easier rents and worse labour shortages). Usefulness/story: it is a faithful retelling with no angle for Ukrainians in Canada, such as students, workers or people on temporary status. The lede is a statistic. The post ends on provincial figures, not on what comes next. No quote carries the story, and the source has none.

### akwesasne-policing

**Поліція могавків і Провінційна поліція Онтаріо спільно патрулюватимуть річку та шосе**

Рада могавків Аквесасне (Mohawk Council of Akwesasne) і Провінційна поліція Онтаріо (OPP) підписали п'ятирічну угоду на 12 млн доларів. Поліцейська служба могавків Аквесасне (Akwesasne Mohawk Police Service) разом з OPP патрулюватиме річку та шосе поблизу громади. Про це в понеділок повідомили в раді.

Громада Аквесасне розташована на стику кордонів Онтаріо, Квебеку та штату Нью-Йорк. За ці кошти збудують новий поліцейський відділок на острові Корнуолл (Cornwall Island) і навчать вісьмох нових поліцейських.

Велика вождиня Лора Бенедикт (Laura Benedict) сказала, що угода визнає: поліція могавків у громаді першою приїжджає на виклики. «Наші поліцейські знають ці води й ці родини. Тепер у них є ресурси, щоб виконувати свою роботу», — сказала вона.

В OPP пояснили, що спільні патрулі зосередяться на боротьбі з контрабандою та на безпеці на воді влітку.

Judge: Accuracy: the source says the Mohawk are "first responders"; "першою приїжджає на виклики" is a small paraphrase/distortion. The "Mohawk Council of Akwesasne" was rendered as "Рада могавків Аквесасне", which is acceptable. The post says the money pays for the station and training but doesn't say it explicitly; "За ці кошти" is OK. Accuracy is otherwise fine, and the 12-word headline limit is met (11 words). Language: mostly natural. "Велика вождиня" is a plausible rendering of Grand Chief. "Стик кордонів" is slightly awkward. The English names in brackets are fine. Headline: a flat procedural summary with no stakes or human angle. It also omits the agreement and its $12 million, and doesn't use the quote about officers knowing the waters and families. Story: the lede is the procedure ("signed an agreement"), and the strongest number and quote are not used up front. The first paragraph's "річку та шосе" is clear, but the post has no why-it-matters angle for Ukrainians in Canada, and it ends with the OPP's focus rather than what's next. It is a correct retelling but not a strong news story. The "summer months" detail is preserved. The post's "Про це в понеділок повідомили в раді" is fine.

### quebec-museum

**Катерина Лисенко показує монреальцям Харків як місто світла, а не лише новин**

Музей сучасного мистецтва Монреаля (Musée d'art contemporain de Montréal) відчиняє двері для відвідувачів у суботу. Будівля на Place des Arts чотири роки була на реконструкції, яка коштувала 40 млн доларів.

Першою експозицією став огляд творчості художниці Катерини Лисенко (Kateryna Lysenko). Вона народилася в Харкові, а з 1998 року живе в Монреалі. На виставці — 60 робіт, зокрема серія великих полотен, які Лисенко написала після поїздки до рідного міста 2023 року.

На попередньому показі в четвер художниця пояснила свій задум: «Я хотіла, щоб люди побачили Харків як місто світла, студентів і музики, а не лише як місце з новин».

Після ремонту музей отримав ще 2000 квадратних метрів виставкових площ і новий вхід з боку вулиці Сент-Катрін (Sainte-Catherine). Також там з'явилася безкоштовна публічна тераса.

Виставку можна відвідати до 12 квітня. Щопершої неділі місяця вхід до музею безкоштовний.

Judge: Accuracy: facts match the source. Minor point: "Першою експозицією" and "відчиняє двері" are fine. "Reopens" is conveyed. The "після ремонту ... ще 2000 кв. м" is OK ("added"). No invented facts. Language: mostly natural; "огляд творчості" is fine; "Щопершої неділі місяця" is slightly awkward, "першої неділі кожного місяця" would be more natural; "відчиняє двері для відвідувачів" is slightly cliché; "попередній показ" OK. Headline: 12 words, human angle, good, but the museum is not named, and "показує монреальцям" slightly overstates since the show is not only for Montrealers. The reopening and Lysenko's name are bare for readers. Story: the lede opens with the museum reopening rather than the artist or number, and the quote sits mid-article; the end gives practical info (until 12 April, free Sundays) which is good, but the 'why it matters to Ukrainians in Canada' is not made explicit. The post has no 'what to do' list, so no extra problems.

### cra-ccb-tips

**Сім'ї без декларації до 30 квітня можуть втратити допомогу на дітей**

Сім'ї, які не подадуть податкову декларацію, ризикують залишитися без виплат канадської допомоги на дітей (CCB) уже з липня. Про це попереджає Агенція доходів Канади (CRA). Декларацію потрібно подати до 30 квітня, навіть якщо торік у родини не було доходу.

Розмір допомоги щороку в липні перераховують за чистим доходом сім'ї за попередній рік. Якщо в CRA немає декларації від обох батьків, виплати зупиняють, доки документ не подадуть і не опрацюють. Для дитини віком до шести років максимальна допомога наразі становить 8 157 доларів на рік.

Що можна зробити:
• Домовтеся, щоб обоє батьків подали декларацію до 30 квітня, навіть якщо хтось торік не мав доходу.
• Якщо ще не оформили CCB, подайте заявку в CRA My Account після отримання SIN або поштою — з формами RC66 і RC66SCH.
• У формі RC66SCH вкажіть статус резидента та дохід за межами Канади.
• Якщо дохід невисокий, зверніться до громадської волонтерської податкової клініки — там допоможуть подати декларацію безкоштовно.

Failed checks: glossary: not used: номер соціального страхування (SIN)

Judge: Facts match the source (April 30, July recalculation, both parents' returns, $8,157, RC66/RC66SCH, volunteer clinics). Problems: (1) SIN is used bare. The glossary requires "номер соціального страхування (SIN)" on first mention, so this is a glossary error. (2) CCB is named as "канадської допомоги на дітей (CCB)", which is fine, but the headline uses only the descriptive phrase. (3) The "what to do" list repeats the body text: the April 30 deadline appears twice, and the RC66SCH point splits one fact into two bullets, which is mild padding. (4) The lede is a generic warning. It has no concrete hook such as the July cutoff or the $8,157 figure, and the post ends on a list, not on what happens next. (5) The newcomer angle is only implied. (6) The headline is correct and 10 words, but it is a fairly neutral warning, not a sharp stake.

### health-canada-recall-tips

**Health Canada відкликала три партії дитячої суміші Maple Meadow через бактерію Cronobacter**

Міністерство охорони здоров'я Канади (Health Canada) закликає батьків припинити користуватися трьома партіями сухої дитячої суміші Maple Meadow. Вона може бути забруднена бактерією Cronobacter.

Відкликали банки по 800 грамів із датою «найкраще спожити до» в червні 2027 року. Їх продавали в продуктових магазинах і аптеках по всій країні. Коди партій надруковані на денці кожної банки. Про випадки захворювання не повідомляли.

Інфекція Cronobacter трапляється рідко, але може бути серйозною для новонароджених, особливо для недоношених і дітей з ослабленим імунітетом. Її ознаки: гарячка, поганий апетит, незвичний плач і сильна кволість.

Суміш, яку відкликали, не можна давати дитині. Її слід повернути в магазин, де купили, і отримати гроші назад. Якщо після такої суміші в дитини з'явилися симптоми, потрібно негайно звернутися до лікаря або зателефонувати на номер 811.

Що можна зробити:
• Переверніть банку Maple Meadow і подивіться на денці код партії та дату «найкраще спожити до». Якщо сумніваєтеся, не годуйте нею дитину.
• Запитайте в лікаря чи фармацевта, чим годувати дитину замість відкликаної суміші.
• Стежте за станом дитини, яка пила цю суміш. Якщо з'явилися гарячка, поганий апетит, незвичний плач чи сильна кволість, негайно зателефонуйте лікареві або на номер 811.

Judge: Accuracy: the facts match the source. One small slip: "Про випадки захворювання не повідомляли" is acceptable, but "по всій країні" and "поганий апетит" are loose renderings. The checklist advice to ask a doctor or pharmacist about an alternative is safe general advice. The "Що можна зробити" list also repeats the symptoms and the 811 advice already in the body, which is padding. The list omits the refund step, which is in the source.

Language: mostly natural. "Суміш, яку відкликали" is clumsy. "Відкликали банки" has no subject. "Закликає припинити користуватися" is a bit heavy. "Кволість" is fine.

Headline: it is a neutral procedural summary ("відкликала три партії... через бактерію"). It does not carry the stakes, such as the risk to newborns or the fact that no illnesses have been reported. It is 12 words, which is within the limit. Maple Meadow is not described as a brand, although "дитяча суміш" gives enough context. The headline is correct but flat.

Story: the lede is a procedural restatement of the recall, not a strong hook about babies or what parents should do now. The order is clear but reads as a retelling. The post ends with a list that repeats the body, not with what comes next. It does not say how to tell whether a can is affected beyond checking the code, and it gives no lot numbers, since the source has none.

### region-quebec-story

**Суд Квебеку залишив ліміт на нові дитсадки попри чергу з 33 тисяч дітей**

Апеляційний суд Квебеку (Quebec Court of Appeal) залишив чинним правило, за яким провінція видає не більше 2000 нових дозволів на субсидовані дитячі садки на рік. У списку очікування — близько 33 тисяч дітей, за даними міністерства сім'ї Квебеку.

Правило оскаржила коаліція батьківських організацій. Вона наголошувала, що новоприбулі родини частіше опиняються в списках очікування, тож обмеження несправедливе щодо них.

Суд з цим не погодився. Троє суддів із трьох визнали, що провінція має право планувати розвиток мережі дитсадків. Рішення оголосили в четвер.

Адвокат коаліції Марк-Андре Трамбле (Marc-André Tremblay) повідомив, що його клієнти розглядають можливість звернутися до Верховного суду Канади (Supreme Court of Canada). На це в них є 60 днів.

Failed checks: form: title too long

Judge: Headline has 13 words, over the 12-word limit. "Попри чергу" implies the court ignored the waiting list, which the source does not say, so it is slightly loaded framing. "Дитсадки" and "дитячі садки" are imprecise for subsidized daycare permits, since a kindergarten is a different thing. The facts match the source: 2,000 permits, about 33,000 children, 3-0 ruling, Thursday, 60 days, and the glossary name for the Supreme Court of Canada. The lede is a plain procedural retelling of the ruling. It does not stress why newcomer families, including Ukrainians, should care, even though the source gives that angle. The story does end on what comes next, the possible appeal. There is no direct quote, but the source has none either. Overall it is a correct but flat retelling.

### whole-story

**Грант скоротили на 18 %: у Вінніпезі закриють вечірні курси для працюючих**

Вінніпезька агенція Prairie Welcome Centre, що допомагає новоприбулим, припиняє вечірні курси англійської 31 березня.

Причина — гроші. Цьогорічний грант агенції скоротився на 18 % після зміни в розподілі федерального фінансування для організацій, що допомагають новоприбулим облаштуватися. Денні курси та семінари з пошуку роботи тривають.

Вечірні заняття відвідують переважно люди, які вдень працюють. Виконавча директорка агенції Лена Гарт (Lena Hart) каже, що саме вони залишаться без курсів:

«Це студенти, які мають по дві роботи і дітей удома. Саме їх ми й втратимо».

Торік агенція допомагала приблизно 2400 новоприбулим. Близько 1100 із них приїхали з України за програмою CUAET, а приблизно 300 українців ходять на вечірні курси.

Тим, кого це стосується, пропонують два варіанти. Перший — онлайн-курс, який проводить провінція: реєстрація на нього відкриється 3 березня, а заняття почнуться 7 квітня. Другий — записатися до списку очікування на денні групи агенції.

Відкриті питання:
▪️ Чи зможуть онлайн-курс відвідувати ті, хто працює вдень і має дітей удома?
▪️ Скільки доведеться чекати в списку на денні групи?
▪️ Чи позначиться зміна розподілу федеральних коштів на інших агенціях і послугах для новоприбулих?
▪️ Чи повернуться вечірні курси, якщо зміниться фінансування?

Judge: Accuracy: the facts, numbers and dates match. Minor distortion: the lede to the quote says "саме вони залишаться без курсів", which is a paraphrase of "the ones we will lose". The ~300 figure is reasonably read as Ukrainians, since the source is ambiguous. The "Відкриті питання" block adds speculation not in the source, such as effects on other agencies and whether evening classes might return.
Language: mostly natural. "для працюючих" in the headline is a participle calque, and "для тих, хто працює" would be better. "Тим, кого це стосується" is a bit bureaucratic. "Агенція допомагала" for "served" is acceptable.
Usefulness: the key practical info (two options, registration 3 March, start 7 April) is present. However, the four open questions are padding and speculation. They do not tell readers what to do. The post does not state that the classes are English classes in the headline.
Headline: it is accurate but fairly neutral. It does not say the classes are English, and the human stake (people with two jobs and children) is missing. Its format "Грант скоротили на 18 %: …" is procedural. The agency is unnamed, which is fine.
Story: the lede is a procedural statement rather than a person or a strong hook. The quote is placed well. The ending is a list of unanswered questions rather than what happens next. The Ukrainian angle (CUAET numbers) is only added at the end as a statistic. The glossary term CUAET is used correctly.

### headline-key-idea

**Не хочу ваших 2000 доларів»: фермерка відмовила компанії, яка будує швидкісну залізницю**

«Не хочу ваших 2000 доларів. Ця ферма в нашій родині вже 110 років», — каже Рут Кімбол (Ruth Kimball), яка господарює поблизу Маркдейла (Markdale). Дозволу на обстеження вона досі не підписала.

Власники землі в окрузі Грей (Grey County) знову отримують листи від федеральної компанії Northline, яку створили, щоб спланувати й збудувати пасажирську залізницю Оуен-Саунд (Owen Sound) — Торонто. Вона просить впустити на ділянки її геодезистів і пропонує за доступ 2000 доларів. За словами компанії, польові дослідження потрібні, щоб обрати маршрут.

Група мешканців Stop the Northline Route, яка виступає проти проєкту, стверджує, що дехто з власників отримав пропозицію до 8000 доларів. Northline повідомила, що власники можуть відмовитися, а без письмової згоди обстеження не проводитимуть. З питаннями можна телефонувати до земельного офісу компанії.

Що можна зробити:
• Перш ніж підписувати, уважно прочитайте лист і з'ясуйте, що саме він дозволяє: який доступ, на який час і хто відповідає за можливу шкоду на ділянці.
• Запитання до компанії Northline ставте в земельному офісі й просіть письмову відповідь, щоб усі домовленості були на папері.
• Зверніться до юриста, який працює з нерухомістю чи земельними питаннями, і збережіть копії листа та всього листування.
• Порозмовляйте із сусідами й порівняйте, які пропозиції та умови отримали інші власники.

Judge: Headline calls the line "швидкісна залізниця" (high-speed), but the source only says a passenger rail line. This is an invented detail. Headline is also missing the opening quote mark «. It says the farmer "відмовила компанії", while the source says only that she has not signed. The company is described, but with the wrong description. The body is faithful: $2,000, up to $8,000, 110 years, written permission, and the land office all match. The lede with the quote is strong. The piece ends on a generic advice list and does not say what happens next, for example whether more letters or surveys are coming. The advice list is safe and general and adds no invented specifics. Language is mostly natural, with minor stiffness such as "земельного офісу".

