# Evaluation results

2026-12-13 · model `claude-sonnet-5-5` · prompts `50cada20` · 12/12 posts written · 1/1 bad sources held back · **3/13 passed every check** · 125 Claude calls · $1.92 ($0.160 per post)

| Check | Pass rate |
| --- | --- |
| facts | 75% |
| glossary | 100% |
| people | 100% |
| names_kept | 100% |
| language | 100% |
| form | 92% |
| reviewer | 100% |
| grounded | 100% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 4.25 |
| language | 4.00 |
| usefulness | 3.67 |
| headline | 3.50 |
| story | 3.25 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| rcmp-deepfake | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ucc-mentorship | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 3/4/3 |
| ircc-cuaet-pr | ❌ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | 5/4/4 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| quebec-museum | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| cra-ccb-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| health-canada-recall-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| guard-wrong-source | ✅ guard: held back | | | | | | | | |
| region-quebec-story | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| headline-key-idea | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |

## Details

### min-wage-mb

**Манітоба з 1 жовтня підвищить мінімальну зарплату до 16,50 долара через інфляцію**

Мінімальна оплата праці в Манітобі зросте на 65 центів і з 1 жовтня становитиме 16,50 долара за годину. Про це уряд провінції оголосив у вівторок.

Підвищення прив'язане до рівня інфляції в провінції — цього вимагає закон, ухвалений 2023 року. За словами міністра праці Манітоби Деніела Моро (Daniel Moreau), мінімальну зарплату отримують близько 40 тисяч працівників, здебільшого в роздрібній торгівлі та сфері харчових послуг. Нова ставка діятиме для всіх відпрацьованих годин від 1 жовтня, зокрема для студентів і працівників із неповною зайнятістю.

Під час пресконференції у Вінніпезі Моро пояснив рішення так: «Родини й досі відчувають, скільки коштують продукти й оренда, а це коригування дає змогу зарплатам не відставати від цін».

Торгова палата Манітоби (Manitoba Chambers of Commerce) заявила, що малий бізнес візьме підвищення на себе, але попросила уряд у наступні роки повідомляти роботодавців про зміни раніше. За даними палати, багато її членів і так платять більше за мінімум, щоб залучити працівників.

Ставка в Манітобі залишиться нижчою, ніж у Британській Колумбії, але вищою, ніж у Саскачевані.

Judge: Facts match the source: $16.50, +65 cents, Oct. 1, about 40,000 workers, the 2023 law, the Moreau quote and the BC/Saskatchewan comparison. Accuracy: "Торгова палата Манітоби" renders the plural "Chambers of Commerce" as a single body, and "через інфляцію" in the headline simplifies a legal indexation mechanism. Both are small. Language: "візьме підвищення на себе" is a calque of "would absorb the change". "платять більше за мінімум" is slightly clumsy, and "вище мінімуму" would be more natural. Headline: it is at the 12-word limit and is a plain procedural summary. It does not bring out the human or stakes angle that the editorial note asks for, such as 40,000 workers or the business request for more notice. Story: the lede is a plain restatement of the announcement. It does not open with the number of people affected. The post ends on a BC/Saskatchewan comparison rather than on what comes next, for example the employers' request for more notice. Nothing is said about why this matters to Ukrainian readers, which is honest but leaves the post generic.

### rcmp-deepfake

**Шахраї з дипфейк-відео виманили 2,3 млн доларів у 85 мешканців Метро-Ванкувера**

Канадська королівська кінна поліція (RCMP) повідомила, що 85 мешканців Метро-Ванкувера від початку року втратили через романтичні афери загалом 2,3 млн доларів. Шахраї видають себе за реальних людей за допомогою відео, створеного штучним інтелектом.

Здебільшого шахрай знайомиться з жертвою в застосунку для побачень або в соцмережі. Потім вони спілкуються короткими відеодзвінками, де підроблені обличчя та голос (дипфейк) роблять вигадану особу переконливою.

Коли з'являється довіра, починаються прохання про гроші. Шахраї посилаються на невідкладну медичну допомогу, заблокований банківський рахунок або вигідну інвестицію.

«Дзвінки виглядають справжніми, і саме тому ці афери такі ефективні», — сказала сержантка Прія Сандху (Priya Sandhu) з відділу фінансових злочинів RCMP у Сурреї (Surrey).

Поліція називає кілька тривожних ознак:
▪️ партнер не може зустрітися наживо;
▪️ дзвінок раптово уривається, коли його просять повернути голову;
▪️ від вас вимагають криптовалюту або подарункові картки.

Якщо ви вже надіслали гроші, негайно зверніться до банку. Також повідомте місцеву поліцію та Канадський антишахрайський центр (Canadian Anti-Fraud Centre).

Judge: Accuracy: the headline says scammers "виманили" $2.3M from 85 people. The source says 85 people "reported losing" that amount, so this is slightly stronger than the source. "Романтичні афери" and the other facts match. The glossary name is used correctly. The "Surrey" and "Priya Sandhu" spellings are fine. Added "Sgt." as "сержантка" is fine.
Language: mostly natural. "Видають себе за реальних людей" is fine. "Виманили" is a bit colloquial for a headline. "Спілкуються короткими відеодзвінками" is slightly awkward. "Поліція називає кілька тривожних ознак" is acceptable. The bullet list drops "any request for", so "від вас вимагають" is a small shift. The source says the signs include "any request", and the post says "вимагають" (demand).
Headline: it has a clear subject and verb, one idea and is under 12 words. It is a neutral summary. The editor's note asks for a headline that carries the tension or human stakes, and this one is only a figures summary. It also leaves out that this is an RCMP warning and that the scam is a romance scam. "Дипфейк-відео" is not explained.
Story: the lede opens with the RCMP announcement rather than the strongest hook, and the figures are given in the headline and again in the lede. The quote is placed well. The ending is practical advice, which works, but it is the standard "what to do" step and nothing more. A good lede could have opened with the deceptive video calls. Overall it is a correct, clear retelling but not a standout newsroom piece.

### ucc-mentorship

**В Едмонтоні 120 волонтерів допоможуть прибулим за програмою CUAET уникнути помилок**

В Едмонтоні 120 волонтерів підтримуватимуть українців, які приїхали до Канади за програмою CUAET (Canada-Ukraine Authorization for Emergency Travel). Переважно це українці Канади, які працюють у робітничих фахах, медицині та інженерії.

Програму наставництва започаткувала Провінційна рада Альберти Конгресу українців Канади (КУК). Координаторка програми Галина Мороз (Halyna Moroz) пояснює, навіщо вона потрібна: «Багато людей приїхали з високою кваліфікацією, але не знають, як тут усе працює, і ніхто їм цього не пояснює». За її словами, наставник заощаджує місяці спроб і помилок.

Кожен наставник зустрічатиметься зі своїм підопічним щонайменше двічі на місяць упродовж пів року. Він допомагає шукати роботу, визнавати кваліфікації, орендувати житло та заповнювати державні форми.

Програму фінансує Prairie Bridges Foundation — приватний фонд із Калгарі. Він пообіцяв виділити 250 тисяч доларів протягом двох років.

Заявки приймають до 15 січня — і від новоприбулих, і від тих, хто хоче стати наставником. Якщо вистачить коштів, наступного року рада планує поширити програму на Калгарі.

Judge: Accuracy: the lede and headline say 120 volunteers will "support" newcomers, but the source says the program pairs newcomers with 120 mentors; "most of them" (ukrainian Canadians) is rendered as "переважно це українці Канади", which is fine. The English name of CUAET in brackets is fine per glossary, but "Prairie Bridges Foundation" is described adequately. "Пообіцяв виділити" matches "committed" loosely, OK. "Заощаджує місяці спроб і помилок" is a paraphrase of the quote, acceptable but it duplicates the quote (the quote is repeated in indirect speech = padding). Headline: "допоможуть уникнути помилок" is vague and reframes the news; it omits that the program is launched by the Ukrainian Canadian Congress and that it is a mentorship program; "прибулим" is clumsy; it does not state the main news (launch of a mentorship program). Editor's note asks for the key idea/human stakes, and the headline only partially does it. The headline is also 12 words, at the limit. Language: "прибулим", "підопічним" are slightly off in register; "робітничих фахах" is a weak rendering of "trades" (better: кваліфікованих робітничих професіях / будівельних ремеслах); "Конгрес українців Канади (КУК)" is only mentioned as "Провінційна рада Альберти Конгресу українців Канади (КУК)", acceptable. Story: lede starts with a number, but is generic and does not say that a mentorship program was launched; the quote is repeated; ends with expansion to Calgary, which is a fine ending, but the application deadline is placed before it with no year/ how to apply; no mention of where to apply (not in source). Mostly a competent retelling, not a standout story.

### ircc-cuaet-pr

**Українці, які приїхали за CUAET, зможуть подати на PR: ліміт — 10 000 заяв**

Канада відкриває новий шлях до постійного резидентства (PR) для українців, які приїхали за програмою CUAET. Міністерство імміграції, біженців і громадянства Канади (IRCC) прийматиме до 10 000 заяв, починаючи з 2 березня. Про це відомство повідомило в четвер.

Умови такі. Потрібен щонайменше рік роботи на повну ставку в Канаді, набутий уже після приїзду за CUAET. Також потрібен результат мовного тесту: не нижче 5 за CLB з англійської або за NCLC з французької.

До заяви можна включити членів родини, які перебувають у Канаді. Заявники поза Квебеком також повинні мати намір жити поза Квебеком: ця провінція сама відбирає імміґрантів.

Конгрес українців Канади (Ukrainian Canadian Congress, КУК) привітав рішення, але назвав ліміт замалим. З 2022 року за програмою CUAET до Канади приїхало понад 300 000 українців. За даними КУК, десятки тисяч із них досі мають тимчасовий статус.

Міністерство обіцяє оприлюднити посібник для заявників і перелік потрібних документів за два тижні до відкриття.

Failed checks: facts: missing: CLB 5; form: title too long

Judge: Facts all match the source (10,000 cap, March 2, 1 year full-time work after CUAET arrival, CLB/NCLC 5, family, Quebec, UCC criticism, 300,000, guide two weeks earlier).
Headline: neutral procedural summary; the editorial note wants the key tension (UCC says the cap is too low vs 300,000+ arrivals). Uses the bare acronyms CUAET and PR without description, and "ліміт — 10 000 заяв" is clipped, telegraphic. It is 12 words, borderline.
Story: lede is procedural; the stakes (cap far below the number of arrivals, tens of thousands still on temporary status) are pushed to paragraph 4; there is no direct quote; "Умови такі." is a flat connector; CLB/NCLC are not explained. Ending on the document publication is an acceptable what's-next.
Language: mostly clean; "імміґрантів" is an odd spelling (standard "іммігрантів"); the glossary form is "Конгрес українців Канади (КУК)", and the added English name is a small deviation.

### statcan-population

**Населення Канади зросло лише на 0,2 % після обмежень для тимчасових резидентів**

Населення Канади в третьому кварталі зросло лише на 0,2 % — найповільніше для цього періоду з 2020 року. Кількість непостійних резидентів за цей час скоротилася на 65 тисяч.

Статистичне управління Канади (Statistics Canada) повідомило в середу, що станом на 1 жовтня в країні налічувалося 41,7 млн осіб. Приріст майже повністю забезпечили люди, які отримали постійне резидентство (PR). До непостійних резидентів належать іноземні студенти й тимчасові іноземні працівники.

Спад стався після обмежень на видачу дозволів на навчання та змін у програмах тимчасової роботи, які федеральний уряд оголосив протягом останніх двох років. Оттава заявляє, що хоче зменшити частку тимчасових резидентів у населенні.

Економісти зазначають: повільніше зростання населення послабить тиск на ціни оренди у великих містах. Водночас воно може загострити нестачу працівників в охороні здоров'я та будівництві.

Найшвидше серед провінцій зростала Альберта — на 0,5 %. В Онтаріо та Британській Колумбії приріст не сягнув і 0,1 %.

Judge: Accuracy: facts and numbers match the source. Minor: "Оттава" is used for the federal government, which is fine, but "обмежень для тимчасових резидентів" in the headline slightly shifts the source's "caps on study permits and changes to work programs". Also "які отримали постійне резидентство (PR)" is a slight expansion of "new permanent residents"; the glossary form is used, but the PR abbreviation is not woven in well. Also "в середу" is kept without a date, which is fine.
Language: mostly natural; "послабить тиск на ціни оренди" and "загострити нестачу працівників" are acceptable. "Спад стався після" is a bit clunky. "Оттава" is better as "Оттава" or "федеральний уряд".
Usefulness: only a retelling, with no explanation of why it matters to Ukrainians in Canada (many are temporary residents or students). No next steps. The two clauses are a bit repetitive: the lede and the second paragraph repeat the 0.2% and the PR point.
Headline: it is neutral and clear but does not carry the key tension, which is the editors' preference: temporary residents leaving and the trade-off between rents and labour shortages. It also implies causation (after restrictions) as the whole story, and says "зросло лише", which is a judging word.
Story: the lede is a number, which is fine, but the story is in source order, ends on provincial figures rather than what's next, and has no quote. The key point (fall of 65,000 non-permanent residents; effects on rents and labour) is not foregrounded in the headline.

### akwesasne-policing

**Поліція могавків Аквесасне й Провінційна поліція Онтаріо спільно патрулюватимуть річку та траси**

Рада могавків Аквесасне (Mohawk Council of Akwesasne) і Провінційна поліція Онтаріо (OPP) підписали п'ятирічну угоду на 12 млн доларів. Про це рада повідомила в понеділок.

Поліцейська служба могавків Аквесасне (Akwesasne Mohawk Police Service) та OPP спільно патрулюватимуть річку й автошляхи поблизу громади. Вона розташована на стику кордонів Онтаріо, Квебеку та штату Нью-Йорк.

Гроші підуть також на новий відділ поліції на острові Корнволл (Cornwall Island) і навчання восьми нових поліцейських.

Головна вождиня Лора Бенедикт (Laura Benedict) наголосила, що угода визнає поліцію могавків першою, хто прибуває на виклики в громаді. «Наші офіцери знають ці води й ці родини. Це дає їм ресурси, щоб виконувати свою роботу», — сказала вона.

В OPP уточнили, що спільні патрулі зосередяться на боротьбі з контрабандою та безпеці на воді в літні місяці.

Judge: Accuracy: mostly faithful. Minor slips: the source says "Mohawk Council of Akwesasne" signed, and the post's "Поліція могавків Аквесасне" in the headline is a loose rendering of the police service. "Головна вождиня" for Grand Chief is acceptable. "Гроші підуть також" is fine. "Прибуває на виклики" is a slight interpretation of "first responders" (OK). The post says the joint patrols are "on the river and highways", which matches the source. The "літні місяці" attachment is ambiguous in the source and the post puts it only on boating safety, which is a reasonable reading.

Language: natural overall. Weaknesses: "на стику кордонів" is a bit clumsy. "Поліцейські" vs "офіцери" is mixed. The English names in brackets are repeated heavily. "Новий відділ поліції" is acceptable for a police station.

Headline: it is neutral and procedural, with no verb about the agreement and no mention of the money or the deal itself. It is a 13-word headline, which is over the 12-word limit. It leaves out the $12M figure and the agreement, which is the news. The editorial note asks for the stakes or the tension. The headline does not describe the OPP, which is the glossary name, but it uses the correct one.

Story: the lede is a procedural statement with no number up front. The $12M figure is not in the headline. The quote is placed well, but the post ends on the OPP's focus with no what's-next. It does not say why it matters to Ukrainians in Canada, and that is honest, but it is a plain retelling. The order is clear, and the first sentence repeats the glossary name correctly.

### quebec-museum

**Музей сучасного мистецтва Монреаля відкривається після реконструкції виставкою художниці з Харкова**

У суботу після чотирирічної реконструкції знову відчиняє двері Музей сучасного мистецтва Монреаля (Musée d'art contemporain de Montréal). Першою в оновлених залах виставляється художниця Катерина Лисенко (Kateryna Lysenko), уродженка Харкова.

Лисенко з 1998 року живе в Монреалі. Ретроспектива охоплює 60 її робіт, серед них серія великих полотен, які вона написала після поїздки до Харкова 2023 року.

«Я хотіла, щоб люди бачили Харків як місто світла, студентів і музики, а не лише як місце з новин», — сказала художниця на попередньому показі в четвер.

Музей розташований у комплексі Place des Arts. Реконструкція коштувала 40 млн доларів. Площа галерей збільшилася на 2 тис. квадратних метрів. З'явилися новий вхід з боку вулиці Сент-Катрін (Sainte-Catherine) і безкоштовна публічна тераса.

Вхід до музею безкоштовний щопершої неділі місяця. Виставка Лисенко триватиме до 12 квітня.

Failed checks: facts: missing: 60 (робіт|творів)

Judge: Facts, numbers and dates all match the source; no invented details. Language is mostly natural, but "Першою в оновлених залах виставляється" and "Ретроспектива охоплює" are a bit stiff. The headline is clear, plain and 11 words, and it has a verb. It is a fairly neutral summary and does not bring out the human angle, which is the Kharkiv-born artist's wish to show her city as more than news. The lede is a straight announcement, with the cost and the new spaces pushed to the fourth paragraph. The Ukrainian angle is present but not developed. The ending (free first Sundays, closing date April 12) is practical and looks ahead, though it is split across two sentences. No "what to do" list, so nothing to check there.

### cra-ccb-tips

**Канада призупинить виплати на дітей з липня родинам без декларації, нагадує CRA**

Канадські родини, які не подадуть податкову декларацію до 30 квітня, ризикують залишитися без виплат на дітей. Про це нагадує Агенція доходів Канади (CRA). Декларація потрібна навіть тим, хто торік не мав доходу, якщо вони хочуть без перерв отримувати канадську допомогу на дітей (CCB).

Розмір допомоги щороку в липні перераховують за чистим доходом родини за попередній рік. Якщо в CRA немає декларації від обох батьків, виплати припиняють, доки її не подадуть і не опрацюють. Максимальна допомога на дитину до шести років тепер становить 8 157 доларів на рік.

Ті, хто нещодавно приїхав і ще не оформив допомогу, можуть подати заявку через особистий кабінет CRA My Account після отримання номера соціального страхування (SIN). Інший спосіб — надіслати поштою форму RC66 разом із формою RC66SCH, де запитують про статус резидентства та доходи за межами Канади.

Безкоштовно подати декларацію можна через громадські волонтерські податкові клініки. Вони допомагають людям з невисокими доходами.

Що можна зробити:
• Подайте декларацію до 30 квітня, навіть якщо торік не мали доходу, і простежте, щоб це зробив і другий з батьків.
• Якщо ще не оформили CCB, отримайте SIN і одразу подайте заявку в особистому кабінеті CRA My Account.
• Хочете подати заявку поштою — заповніть форми RC66 і RC66SCH та підготуйте дані про статус резидентства й доходи за межами Канади.
• Маєте невисокий дохід — зверніться до громадської волонтерської податкової клініки, щоб подати декларацію безкоштовно.

Judge: Headline: "Канада призупинить виплати" makes the whole country the actor and reads like a new policy, though it is a CRA reminder of an existing rule. It also says "призупинить" as if certain, while the source says payments stop only if no return is filed. It is exactly 12 words and shows the stakes. Accuracy: the facts and numbers match. The 2026 tax-year label is dropped, which is harmless, and the "tax clinics help people with modest incomes" line is faithful. Language: mostly natural. "Виплати на дітей" and "канадська допомога на дітей" are used loosely, and "громадські волонтерські податкові клініки" is a bit heavy. Story: the lede is a deadline reminder, not a human angle or a concrete change. The body is a straight retelling with no quote. It ends with an action list that repeats the body instead of saying what comes next, for example that payments are recalculated in July. The list is safe and adds no invented specifics.

### health-canada-recall-tips

**У Канаді відкликали три партії дитячої суміші Maple Meadow через можливу бактерію**

Міністерство охорони здоров'я Канади (Health Canada) закликало батьків припинити використання трьох партій сухої дитячої суміші Maple Meadow. Вона може бути заражена бактерією Cronobacter.

Відкликання стосується банок по 800 грамів із терміном придатності в червні 2027 року. Їх продавали в продуктових магазинах і аптеках по всій країні. Коди партій надруковані на дні кожної банки. Про випадки захворювання не повідомляли.

Інфекції, які спричиняє Cronobacter, трапляються рідко, але можуть бути небезпечними для новонароджених. Найбільший ризик — для дітей, що народилися передчасно або мають ослаблений імунітет. Симптоми: гарячка, відмова від їжі, незвичний плач і сильна кволість.

Відкликану суміш не можна давати дітям. Її можна повернути в магазин, де її купили, і отримати гроші назад. Якщо після такої суміші в дитини з'явилися симптоми, одразу телефонуйте лікареві або на номер 811.

Що можна зробити:
• Перевірте банки вдома: на денці знайдіть код партії та термін придатності (червень 2027 року) і порівняйте з кодами у повідомленні про відкликання.
• Якщо банка під відкликання підпадає, відставте її окремо від інших, щоб випадково не використати, і віднесіть до магазину по гроші.
• Стежте за дитиною, яка пила таку суміш: за гарячки, відмови від їжі, незвичного плачу чи кволості одразу телефонуйте лікареві або на 811.
• Перш ніж змінювати марку суміші, порадьтеся з лікарем або фармацевтом, особливо якщо дитина народилася передчасно.

Judge: Accuracy: facts match the source (three lots, 800 g cans, June 2027, no illnesses, refund, 811); the glossary name is used correctly. The advice to compare codes "with the recall notice" and to talk to a doctor before changing brands is general and safe, with no invented specifics.
Language: mostly natural. "під відкликання підпадає", "по гроші" and "за гарячки" are clumsy or colloquial. "Гарячка" would read better as "підвищена температура".
Usefulness: clear and practical. The symptoms and the 811 advice are repeated almost word for word in the body and in the action list, which is padding.
Headline: it is a correct, neutral summary at 12 words. It does not state the stakes the editors want (risk to newborns). "Можлива бактерія" is vague, because Cronobacter is not named. The Maple Meadow brand is not described.
Story: it is a straight retelling in the source's order, with a procedural lede ("Health Canada urged parents to stop using…"). It has no stronger angle, such as the risk to premature babies, and it ends with a list rather than what comes next (for example, no mention of updates from Health Canada).

### region-quebec-story

**Суд Квебеку залишив ліміт на нові дозволи для дитсадків попри довгу чергу**

Апеляційний суд Квебеку (Quebec Court of Appeal) залишив чинним правило, за яким провінція видає щороку не більше 2000 нових дозволів на субсидовані дитячі садки. У черзі на місце, за даними міністерства у справах сімей, близько 33 тисяч дітей.

Рішення, ухвалене трьома суддями проти нуля, оголосили в четвер. Суд відхилив скаргу коаліції батьківських організацій.

Коаліція стверджувала, що ліміт несправедливий щодо новоприбулих родин. За її словами, саме вони частіше опиняються у списках очікування.

Суд з цим не погодився. На його думку, провінція має право планувати, як розвивати мережу дитсадків.

Адвокат коаліції Марк-Андре Трембле (Marc-André Tremblay) повідомив, що його клієнти розглядають можливість оскаржити рішення у Верховному суді Канади (Supreme Court of Canada). На це в них є 60 днів.

Failed checks: facts: missing: 3[-–—:]0|одноголосно|трьох суддів|троє суддів|усі троє

Judge: Accuracy: the facts match the source. Minor issues: "не більше 2000 нових дозволів щороку" is fine. "Провінція видає" is a slight paraphrase of "caps". "Попри довгу чергу" in the headline is an interpretive link that the source doesn't state as the court's reasoning. Language: mostly natural. "Скарга" for "challenge" is acceptable, though "позов" or "оскарження" would fit better. "Суд з цим не погодився" is fine. "У черзі на місце" is slightly clumsy. The English name in parentheses after the Supreme Court of Canada is redundant. The glossary name is used correctly. Headline: 12 words or fewer, with a subject and a verb, and it is clear. It is a procedural summary and doesn't carry the tension the editors want (newcomer families, 33,000 children waiting), and "дитсадків" is a loose term for subsidized daycare centres. Story: it opens with the legal ruling rather than the people affected. The 33,000 children are buried in the lede, and the post never says why it matters to newcomer families (the audience). The quote is not used, and the ending is a reasonable "what's next" but is thin: it has no note that the lawyer only said they are "considering" an appeal. It is a correct retelling but not newsroom-ready.

### whole-story

**Через скорочення гранту у Вінніпезі закриють вечірні курси англійської для працюючих**

Агенція Prairie Welcome Centre у Вінніпезі закриває вечірні курси англійської 31 березня, бо її грант цього року скоротився на 18%.

Грант зменшився через зміну в розподілі федеральних коштів на поселення. Денні курси та семінари з пошуку роботи агенція зберігає.

Виконавча директорка агенції Лена Гарт (Lena Hart) каже, що вечірні заняття відвідували переважно люди, які вдень працюють.

«Це студенти, які мають по дві роботи і дітей удома. Саме їх ми й утратимо», — сказала вона.

Торік агенція обслужила близько 2400 новоприбулих. Приблизно 1100 із них приїхали з України за програмою CUAET, а близько 300 із цієї групи ходять на вечірні курси.

Студенти можуть перейти на онлайн-курс від провінції, який стартує 7 квітня, або попроситися до списку очікування на денні курси. Реєстрація на онлайн-курс відкривається 3 березня.

Judge: Facts, numbers and dates all match the source, and nothing is invented.
Language: "обслужила" is a bureaucratic calque, and "допомогла" or "відвідали" would be more natural. "для працюючих" in the headline is slightly clumsy. "приїхали з України за програмою CUAET" is acceptable.
Headline: it is a neutral summary of the procedure (funding cut, classes closed). The editorial note asks for the human stake, and the headline does not name the people who lose out: workers with two jobs and children, including Ukrainian newcomers. It is also somewhat vague about who is affected.
Story: the lede is a flat statement of the cut. It does not open with the human angle or the Ukrainian relevance. The grant cut is stated twice, in the first and second paragraphs. The strong quote sits in the middle and is not tied to the Ukrainian audience. The ending with dates and options is good, because it says what happens next.

### headline-key-idea

**«Мені не потрібні ваші 2000 доларів»: фермерка відмовила залізничній компанії Northline**

«Мені не потрібні ваші 2000 доларів. Ця ферма в моїй родині вже 110 років», — каже Рут Кімбол (Ruth Kimball), яка господарює біля Маркдейла (Markdale) в окрузі Грей (Grey County). Новий запит компанії Northline на обстеження своєї землі вона не підписала.

Northline — федеральна компанія, створена для планування й будівництва запропонованої пасажирської залізниці Оуен-Саунд (Owen Sound) — Торонто. Нові листи надходять власникам землі: компанія просить дозволити її бригадам вийти на ділянки. За доступ вона пропонує по 2000 доларів і пояснює, що польові дослідження потрібні, щоб обрати маршрут.

Група мешканців Stop the Northline Route, яка виступає проти проєкту, стверджує, що деяким власникам пропонували до 8000 доларів. Northline наголошує: власники можуть відмовитися, а без письмового дозволу обстежень не проводитимуть. З питаннями можна телефонувати до земельного офісу компанії.

Що можна зробити:
• Не підписуйте лист одразу: дайте собі час зважити пропозицію й вирішити, чи пускати бригади на свою землю.
• Запишіть запитання про обстеження — коли, на яких ділянках, як довго — і поставте їх у земельному офісі компанії Northline.
• Уважно прочитайте весь документ до підпису й збережіть копію листа та всього листування.
• Хочете порадитися — зверніться до юриста, який працює із земельними питаннями.

Judge: Accuracy: the headline says the farmer "відмовила" (refused) the company, but the source only says she has not signed and rejected the $2,000 in a quote. This is a slight overstatement. The other facts match: 110 years, $2,000, up to $8,000, written permission, land office.
Language: generally natural. "дозволити її бригадам вийти на ділянки" is slightly calque-like; "допустити бригади на ділянки" would be better. Stop the Northline Route is left in Latin script, which is acceptable.
Headline: the quote and the human reaction fit the editorial note, and it is 11 words with no private name. Northline is only loosely described as "залізничній компанії" (it does not say federal or what the project is), and "відмовила" is stronger than the source supports.
Story: the lede is a person and a quote, and the order is clear. The ending is a phone-the-land-office line rather than a real "what's next". The advice list is generic and partly repeats itself (read the document, keep copies, ask questions). It adds no invented specifics and is safe.

