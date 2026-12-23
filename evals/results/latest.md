# Evaluation results

2026-12-23 · model `claude-sonnet-5-5` · prompts `fe517e44` · 12/12 posts written · 1/1 bad sources held back · **1/13 passed every check** · 156 Claude calls · $2.61 ($0.218 per post)

| Check | Pass rate |
| --- | --- |
| facts | 83% |
| glossary | 100% |
| people | 100% |
| names_kept | 92% |
| language | 100% |
| form | 83% |
| reviewer | 92% |
| grounded | 92% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 4.08 |
| language | 3.92 |
| usefulness | 3.75 |
| headline | 3.67 |
| story | 3.42 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| rcmp-deepfake | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | 5/4/4 |
| ucc-mentorship | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ircc-cuaet-pr | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| quebec-museum | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| cra-ccb-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | 5/4/4 |
| health-canada-recall-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| guard-wrong-source | ✅ guard: held back | | | | | | | | |
| region-quebec-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 2/3/3 |
| headline-key-idea | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |

## Details

### min-wage-mb

**У Манітобі мінімальна зарплата зросте до 16,50 долара на годину**

Нова ставка діятиме з 1 жовтня. Вона на 65 центів вища, ніж зараз. Про це уряд провінції оголосив у вівторок.

Мінімальну зарплату підвищують відповідно до рівня інфляції в провінції. Так вимагає закон, ухвалений у 2023 році.

За словами міністра праці Деніела Моро, мінімальну зарплату отримують близько 40 тисяч працівників. Здебільшого вони працюють у магазинах і закладах харчування. На пресконференції у Вінніпезі міністр сказав, що родинам досі дошкуляють ціни на продукти й оренду. Тому підвищення має допомогти зарплатам не відставати від цін.

Торговельно-промислова палата Манітоби зазначила, що ці витрати ляжуть на малий бізнес. Вона просить уряд у наступні роки попереджати роботодавців раніше. За даними палати, багато її членів і так платять більше за мінімальну ставку, щоб залучити працівників.

Ставка в Манітобі залишиться нижчою, ніж у Британській Колумбії, але вищою, ніж у Саскачевані.

Роботодавці мають платити за новою ставкою за всі відпрацьовані години. Це стосується і студентів, і тих, хто працює неповний день.

Failed checks: names_kept: translated: Manitoba Chambers of Commerce

Judge: Facts match the source. Minor slips: "з 1 жовтня" is dropped from the last paragraph (pay for all hours worked from Oct 1), so it is slightly less precise. The chamber's name is rendered as "Торговельно-промислова палата Манітоби", which is an adaptation of "Manitoba Chambers of Commerce". Language: "платять більше за мінімальну ставку" is awkward and should be "більше, ніж мінімальна ставка". "Тому підвищення має допомогти…" is a slightly stiff paraphrase. The minister's quote is turned into indirect speech, so the line that carries the story is lost. Headline is natural, with one fact, but doesn't say when. The lede is a plain restatement, with no concrete "what changes for a worker" angle such as the annual gain. The ending is a practical note, not a look ahead, and the post doesn't say what the chamber wants next beyond the notice request.

### rcmp-deepfake

**Шахраї з дипфейками вдавали закоханих і виманили в жителів Метро-Ванкувера 2,3 мільйона доларів**

Канадська королівська кінна поліція (RCMP) попереджає: шахраї заводять онлайн-романи з мешканцями Метро-Ванкувера й видають себе за реальних людей. Для цього вони використовують відео, створене штучним інтелектом. Цього року про втрату грошей повідомили 85 жителів регіону. Загалом ідеться про 2,3 млн доларів.

Найчастіше шахрай знайомиться з людиною в застосунку для знайомств або в соцмережах. Потім він кілька разів коротко спілкується з нею по відео. Його обличчя й голос під час цих дзвінків підроблені за допомогою штучного інтелекту. Такі підробки називають дипфейками, і виглядають вони переконливо.

Саме тому, що дзвінки здаються справжніми, ці шахрайства такі ефективні, пояснює сержантка Прія Сандху з відділу фінансових злочинів RCMP у Саррі. За її словами, коли людина вже довіряє шахраєві, він починає просити гроші. Каже, що терміново потрібні кошти на лікування або що його рахунок у банку заблокували. Буває, що пропонує вигідні інвестиції.

Поліція називає кілька ознак обману:
— партнер не може зустрітися наживо;
— дзвінок раптово обривається, коли ви просите співрозмовника повернути голову;
— у вас просять криптовалюту або подарункові картки.

Якщо ви вже переказали гроші, негайно зв'яжіться з банком. Також повідомте місцеву поліцію і Канадський антишахрайський центр (Canadian Anti-Fraud Centre).

Failed checks: form: title too long; reviewer: Немає в джерелі: The draft expands RCMP as Royal Canadian Mounted Police; the source gives only the abbreviation and does not spell it out.; grounded: 1 of 12 facts not found in the source

Judge: Facts match the source; the RCMP name follows the glossary. Headline: long, with two verbs. «Виманили» is a bit loose, because the source says 85 people reported losses. The headline also drops "this year" and the police warning, which is the real news. Language: mostly natural, but a few phrases are stiff or translated: «Каже, що терміново потрібні кошти», and the sentence «Саме тому, що… ці шахрайства такі ефективні, пояснює…». The scammer is assumed to be male («він»), which the source doesn't say. The English name in brackets for the Canadian Anti-Fraud Centre is acceptable but unneeded. Story: the lede is solid with the numbers, but the quote is paraphrased and the strongest line is flattened. The ending is practical advice, which is fine. The post doesn't say why this matters to Ukrainians in particular, which is honest.

### ucc-mentorship

**В Едмонтоні 120 волонтерів стануть наставниками для новоприбулих українців**

Допомагатимуть українцям, які приїхали до Канади за програмою CUAET. Наставництво в Едмонтоні започаткувала Альбертська провінційна рада Конгресу українців Канади (КУК).

Більшість наставників — українці Канади, які працюють у робітничих професіях, медицині та інженерії.

Кожен новоприбулий зустрічатиметься зі своїм наставником щонайменше двічі на місяць упродовж півроку. Наставник допоможе шукати роботу, підтверджувати кваліфікацію, орендувати житло й заповнювати державні форми.

Координаторка програми Галина Мороз пояснює, навіщо це потрібно. За її словами, багато хто приїхав із чималим професійним досвідом, але не знає, як тут усе працює, а підказати нікому. Наставник, каже вона, економить місяці спроб і помилок.

Гроші на програму дає Prairie Bridges Foundation, приватний фонд із Калгарі. Він пообіцяв 250 тисяч доларів на два роки.

Заявки від новоприбулих і від охочих стати наставниками приймають до 15 січня. Наступного року рада планує поширити програму й на Калгарі, якщо вистачить грошей.

Judge: Accuracy: nearly all facts match. Small issues: "120 volunteers will become mentors" is fine. "Прoграма CUAET" is used correctly. "Наставництво ... започаткувала" is fine. The post says the quote is paraphrased, which is faithful, but "міcяці спроб і помилок" is fine. Minor slip: "робітничих професіях" is a loose rendering of "trades" (usually "кваліфіковані робітничі професії"/"будівельні фахи"); the glossary name КУК appears only once, with the "Альбертська провінційна рада" described correctly. Language: mostly natural; "заповнювати державні форми" is slightly calqued (better "державні анкети/заяви"); "Наставництво... започаткувала" is a bit stiff; "Гроші на програму дає" is OK; "поширити програму й на Калгарі" is OK; "Prairie Bridges Foundation" in Latin is acceptable. Headline: one natural fact, no names, but "стануть наставниками" is slightly bland and does not say that the program is new or what it offers. Story: a correct, orderly retelling, but the lede is plain and not strong. The quote is paraphrased rather than used directly, so the line that carries the story is lost. It does not tell readers how to apply (no contact details in the source) and ends with the Calgary plan, which is acceptable. The 15 January deadline is buried near the end, though it is the most actionable item for readers. The year of the deadline is not given in the source, and the post does not invent one.

### ircc-cuaet-pr

**Українці з CUAET зможуть подати заявку на постійне резидентство з 2 березня**

Міністерство імміграції, біженців і громадянства Канади (IRCC) оголосило в четвер, що українці, які приїхали за програмою CUAET, матимуть новий шлях до постійного резидентства (PR). Міністерство прийме не більше 10 000 заявок.

Щоб подати заявку, треба відповідати двом умовам:

▪️ щонайменше рік пропрацювати в Канаді на повну зайнятість, причому вже після приїзду за програмою CUAET;
▪️ скласти мовний тест на рівень не нижче 5 за шкалою CLB для англійської або NCLC для французької.

У ту саму заявку можна включити членів родини, які перебувають у Канаді. Якщо заявник живе поза Квебеком, він має й надалі планувати жити за межами цієї провінції, бо Квебек сам відбирає іммігрантів.

Конгрес українців Канади (КУК) привітав рішення, але вважає, що 10 000 заявок — це замало. З 2022 року за програмою CUAET приїхали понад 300 000 українців. За даними КУК, десятки тисяч із них досі мають тимчасовий статус.

Заявки почнуть приймати 2 березня. За два тижні до цього міністерство імміграції Канади опублікує посібник для заявників і перелік потрібних документів.

Failed checks: facts: missing: CLB 5

Judge: Facts, numbers and dates match the source, and the glossary names are used correctly. Language: "на повну зайнятість" is a calque (better "на повний робочий день"). "Шлях до постійного резидентства" and "скласти тест на рівень" are slightly translated. Headline: "Українці з CUAET" is a bit compressed, and "програма" is missing. It is otherwise one natural fact. Story: the lede is an attributive "IRCC announced on Thursday" and the 10,000 cap comes late. It has no mention of how many people this could cover compared with the 300,000 arrivals until the end. The ending with the next step (guide published two weeks before) is good.

### statcan-population

**Населення Канади за третій квартал зросло лише на 0,2%**

У третьому кварталі населення Канади росло найповільніше для цієї пори року з 2020-го. Такі дані в середу оприлюднило Статистичне управління Канади (Statistics Canada).

Станом на 1 жовтня в країні жило 41,7 млн людей. Населення зросло майже виключно завдяки новим постійним резидентам. А от тимчасових мешканців, серед яких іноземні студенти й працівники, стало на 65 тисяч менше.

Так сталося тому, що за останні два роки федеральний уряд обмежив видачу дозволів на навчання і змінив програми тимчасової праці. В Оттаві кажуть, що хочуть, аби частка тимчасових резидентів серед населення була меншою.

Економісти кажуть, що коли населення зростає повільніше, попит на оренду житла у великих містах слабшає. Водночас у медицині та будівництві може ще більше бракувати працівників.

Серед провінцій найшвидше зростало населення Альберти — на 0,5%. В Онтаріо та Британській Колумбії воно збільшилося менш ніж на 0,1%.

Judge: Accuracy: the source says the decline "follows" the caps, but the post states a firm cause ("Так сталося тому, що"). "Pressure on rents" became "demand for rental housing weakens", which is a small shift. Language: the text is mostly natural, but "Так сталося тому, що" is clunky. "Тимчасові мешканці" and "тимчасові резиденти" are used for the same group, which is inconsistent. Usefulness and story: it is a faithful retelling with no padding, but it never says what this means for Ukrainians in Canada (newcomers on temporary status, students, workers, renters). The lede is a plain statistic. The ending is provincial figures, not what comes next. The headline is natural and has one fact, but it is generic and has no human angle.

### akwesasne-policing

**Поліція могавків і поліція Онтаріо разом патрулюватимуть річку й траси біля Аквесасне**

Поліція Аквесасне і Провінційна поліція Онтаріо (OPP) виходитимуть на спільні патрулі за новою угодою, про яку в понеділок повідомила рада могавків. Угода розрахована на п'ять років і коштує 12 мільйонів доларів. Громада Аквесасне лежить на межі Онтаріо, Квебеку та штату Нью-Йорк.

Гроші підуть і на нову поліцейську дільницю на острові Корнволл, і на навчання вісьмох нових поліцейських.

Головна вождиня Лора Бенедикт каже, що угода визнає: на виклики в громаді першою реагує саме поліція могавків. «Наші поліцейські знають ці води й ці родини. Угода дає їм ресурси, щоб виконувати свою роботу», — сказала вона.

В OPP розповіли, що спільні патрулі передусім боротимуться з контрабандою. Влітку вони також стежитимуть за безпекою на воді.

Judge: Accuracy: "передусім боротимуться з контрабандою" slightly shifts the source, which says patrols focus on smuggling and on summer boating safety (two focuses, not a main one plus an "also"). The Ontario/Quebec/New York line is fine. "Рада могавків" shortens the Mohawk Council of Akwesasne. The $12 million is stated correctly, and the "eight new officers" detail is correct.
Language: reads naturally and the quote is good. Small stiffness: "Угода дає їм ресурси", "на виклики в громаді першою реагує".
Headline: "поліція Онтаріо" is not the glossary form (Провінційна поліція Онтаріо), and it comes before the full name appears in the body. It also leaves out the agreement and the money, so it is a bit flat. It is one natural sentence with one fact.
Usefulness: there is no explanation of why this matters to readers, such as safety on the river and highways or the cross-border setting. That is acceptable without inventing anything, but it stays a plain retelling.
Story: the lede is the joint patrols, with no person or number up front. The post ends on OPP patrol details, not on what happens next, such as when the station or the new officers will arrive. The source gives no such dates, so the post can't say.

### quebec-museum

**Музей сучасного мистецтва в Монреалі відкривається після чотирирічного ремонту**

У суботу Музей сучасного мистецтва Монреаля знову відкриється для відвідувачів. Ремонт будівлі біля Place des Arts тривав чотири роки й коштував 40 млн доларів. Першою в оновленому музеї покажуть виставку харків'янки Катерини Лисенко.

Після ремонту музей став просторішим: нові виставкові зали займають 2000 квадратних метрів. З'явилися ще один вхід, з вулиці Сент-Катрін, і тераса, куди всіх охочих пускатимуть безкоштовно. Щопершої неділі місяця безкоштовним буде і вхід до музею.

Лисенко народилася в Харкові, а з 1998 року живе в Монреалі. На виставці покажуть 60 її робіт. Серед них — серія великих полотен, які вона написала після поїздки до рідного міста у 2023 році.

У четвер музей показали журналістам. Художниця сказала їм: «Я хотіла, щоб люди побачили Харків як місто світла, студентів і музики, а не лише як місце з новин».

Виставка триватиме до 12 квітня.

Failed checks: facts: missing: 60 (робіт|творів)

Judge: Accuracy: the source doesn't say the preview was for journalists, so "показали журналістам" and "сказала їм" are small inferences. "Харків'янка" is also a slight stretch for someone who has lived in Montreal since 1998. The rest matches the source: 4 years, $40M, 2,000 m², Sainte-Catherine entrance, free terrace, free first Sundays, 60 works, 2023 trip, until April 12.
Language: natural and fluent. "Place des Arts" is left in Latin script, which is acceptable. "Нові виставкові зали займають 2000 м²" slightly changes "added 2,000 m²".
Headline: natural, one fact, no private name. It is generic and leaves out the Ukrainian angle (a Kharkiv-born painter), which would draw this audience in.
Story: the lede is the renovation and the Kharkiv artist is only the second thing in it. The quote sits near the end instead of carrying the story. The ending with the exhibition dates is fine. A stronger version would open with Lysenko and Kharkiv.

### cra-ccb-tips

**Щоб не втратити допомогу на дітей, родинам треба подати декларацію до 30 квітня**

Агенція доходів Канади (CRA) нагадує: декларацію мають подати всі родини, які хочуть і далі отримувати канадську допомогу на дітей (CCB). Це потрібно зробити, навіть якщо торік у родини не було доходу.

Щороку в липні CRA перераховує допомогу: її розмір залежить від чистого доходу родини за попередній рік. Якщо в агенції немає декларації когось із батьків, у липні виплати зупиняться. Їх поновлять, коли декларацію подадуть і CRA її обробить. Тепер на дитину до шести років виплачують щонайбільше 8157 доларів на рік.

Новоприбулі, які ще не оформили допомогу, можуть зробити це в особистому кабінеті на сайті CRA (My Account). Для цього потрібен номер соціального страхування (SIN). Можна також надіслати поштою форми RC66 і RC66SCH. У другій питають про статус резидентства і доходи за межами Канади.

Люди з невисоким доходом можуть безкоштовно подати декларацію в громадських податкових клініках. Там їм допоможуть волонтери.

Що можна зробити:
• Подайте декларацію до 30 квітня — обоє батьків, навіть якщо торік не було доходу, — щоб виплати в липні не зупинилися.
• Якщо ще не оформили допомогу, отримайте SIN і подайте заявку в CRA My Account або надішліть поштою форми RC66 і RC66SCH.
• Якщо дохід невисокий, зверніться до громадської податкової клініки: волонтери безкоштовно допоможуть заповнити декларацію.

Failed checks: form: title too long

Judge: Facts match the source: the April 30 deadline, the July recalculation, payments stopping if either parent's return is missing, the $8,157 maximum, My Account and the RC66/RC66SCH forms, and the free volunteer tax clinics. The glossary names are used correctly and only once each. The "what to do" list adds nothing invented.

Minor issues:
- The post leaves out the source's "2026" tax return wording. This is probably sensible, since the year is odd.
- "Для цього потрібен SIN" sits before the mail option, so it could read as required for both routes. The source ties the SIN to My Account.
- The lede is a plain reminder, not a concrete hook such as the July stop in payments or a number.
- The $8,157 figure sits in the middle of the July paragraph and is only loosely connected to it.
- The post ends with a generic list of actions, not a clear "what's next".
- "Тепер... виплачують" is slightly stiff.
- The headline is natural and has one fact, but it is a bit generic.

### health-canada-recall-tips

**У дитячій суміші Maple Meadow може бути небезпечна бактерія**

Міністерство охорони здоров'я Канади (Health Canada) просить батьків не годувати немовлят сухою сумішшю Maple Meadow з трьох партій. У ній може бути бактерія Cronobacter.

Йдеться про банки по 800 грамів. Їх продавали в продуктових магазинах і аптеках по всій країні. На банках указано, що суміш найкраще спожити до червня 2027 року, а коди партій надруковані на денці. Про хворих дітей поки не повідомляли.

Інфекція Cronobacter трапляється рідко, але для новонароджених вона може бути серйозною. Найбільший ризик — для дітей, які народилися раніше строку або мають ослаблений імунітет. Симптоми такі: у дитини гарячка, вона погано їсть, незвично плаче й дуже млява.

Суміш можна повернути в магазин, де її купили, і отримати гроші назад. Якщо після такої суміші в дитини з'явилися симптоми, одразу телефонуйте лікареві або на номер 811.

Що можна зробити:
• Перегляньте банки Maple Meadow по 800 грамів, що є вдома. Знайдіть на денці код партії й подивіться, чи термін спожиття не припадає на червень 2027 року.
• Якщо суміш із відкликаної партії, не годуйте нею дитину. Віднесіть банку в магазин, де купували, і попросіть гроші назад.
• Якщо дитина вже пила таку суміш, стежте за нею. Коли з'явиться гарячка, дитина погано їсть, незвично плаче або дуже млява, одразу телефонуйте лікареві чи на 811.
• Якщо іншої суміші вдома немає, порадьтеся з лікарем або фармацевтом, чим годувати дитину.

Judge: Accuracy: mostly faithful. Minor slips: the "Що можна зробити" list says to check that the "термін спожиття" falls in June 2027 and to look for the lot code on the bottom. But the source never says that the best-before date identifies the recalled cans, only the lot codes do. The post also never says which lot codes are recalled, so the check is not workable. The last bullet (talk to a doctor or pharmacist about what to feed) is general advice and is safe. "Просить не годувати" is fine. Glossary name is used correctly on first mention. Language: mostly natural. A few stiff or translated bits: "Йдеться про", "Інфекція Cronobacter трапляється", "суміш найкраще спожити до". "Термін спожиття" is awkward. The list repeats the body (symptoms, return, 811), which is padding. Headline: natural, one fact, but it is soft and could be more concrete ("Health Canada відкликала..."). It says "може бути" without saying it is a recall, and it has no specific action. Story: the lede is a standard retelling. It does not open with what parents must do, and it does not say that the source gives no lot numbers. The ending is a repeated list, not a next step. The body and the list repeat each other.

### region-quebec-story

**Суд дозволив Квебеку й далі обмежувати кількість нових субсидованих дитсадків**

Коаліція батьківських організацій програла справу в Апеляційному суді Квебеку. Вона оскаржувала правило, за яким провінція видає не більше 2000 нових дозволів на субсидовані дитсадки на рік. Рішення оголосили в четвер, усі троє суддів ухвалили його одностайно.

Коаліція вважає, що ліміт несправедливий щодо новоприбулих родин, бо саме вони частіше стоять у черзі на місце в дитсадку. Суд із цим не погодився. Він визнав, що провінція має право сама планувати, як розширювати мережу дитсадків.

Черга тим часом велика. За даними міністерства сім'ї, місця чекають близько 33 тисяч дітей.

Адвокат коаліції Марк-Андре Трембле повідомив, що його клієнти думають, чи звертатися до Верховного суду Канади. Подати апеляцію можна протягом 60 днів.

Judge: Accuracy: "усі троє суддів ухвалили його одностайно" is a fair reading of 3-0. "Subsidized daycare" is rendered as "субсидовані дитсадки", which is fine. The source says the lawyer is "considering an appeal", and the post says "думають, чи звертатися". The 60-day deadline is stated as a general rule ("Подати апеляцію можна протягом 60 днів"), although the source ties it to the Supreme Court appeal. This is acceptable but slightly loose, and the start date is not given. The post adds "Черга тим часом велика", which is mild editorializing. "Рішення оголосили в четвер" is fine.
Language: mostly natural. "Стоять у черзі на місце" is fine, and "місця чекають близько 33 тисяч дітей" is a bit stiff. "Коаліція батьківських організацій" is a little heavy. "Ліміт" and "правило" are fine.
Headline: natural, with one fact and no private name. It is slightly long. "Дитсадків" with "нових субсидованих" is slightly clumsy, since the cap is on permits and not on daycares themselves. "Дозволив обмежувати" is acceptable.
Story: the lede is a correct summary but not a strong one, as it has no person or concrete effect. The post doesn't say why it matters to newcomer families in Canada beyond the coalition's argument. The lawyer's quote is paraphrased only. It ends on what's next (a possible appeal), which is good. It's a correct retelling and not more than that.

### whole-story

**Близько 300 українців у Вінніпегу втратять вечірні курси англійської**

Вечірні курси закриє 31 березня Prairie Welcome Centre — організація, що допомагає новоприбулим. Ідеться про українців, які приїхали за програмою CUAET.

Причина в тому, що федеральні гроші на допомогу людям, які нещодавно приїхали до Канади, тепер розподіляють інакше. Через це центр цього року отримав грант, на 18% менший, каже його директорка Лена Гарт.

Торік центр допоміг близько 2400 новоприбулим. Приблизно 1100 із них приїхали з України.

На вечірні курси ходили переважно ті, хто вдень працює. За словами Гарт, саме вони постраждають найбільше:

«Це студенти, які мають дві роботи й дітей удома. Саме їх ми й втратимо».

Денні курси та семінари з пошуку роботи триватимуть і далі.

Студенти вечірніх курсів мають два варіанти. Вони можуть перейти на онлайн-курс, який веде провінція, або стати в чергу на денні курси.

Відкриті питання:
▪️ Чи зможуть ті, хто працює вдень, ходити на онлайн-курс або на денні заняття?
▪️ Скільки доведеться чекати на денні курси і чи вистачить там місць для всіх?
▪️ Чи повернуться вечірні курси?
▪️ Чи вистачить місць на онлайн-курсі для всіх вечірніх студентів?

Записатися на онлайн-курс можна буде з 3 березня, а заняття почнуться 7 квітня.

Judge: Accuracy: the post says about 300 Ukrainians will lose the classes, but the source says roughly 300 of the Ukrainians attend evening classes, and the classes are open to all newcomers, not only Ukrainians. The post says "Ідеться про українців, які приїхали за CUAET", which narrows the story wrongly and distorts it. "Центр допоміг 2400" is a slight rewording of "served". "Вечірні курси закриє 31 березня" is fine. The source says "waiting list", rendered as "стати в чергу", which is acceptable. "Студенти" is fine. The "Відкриті питання" list is invented speculation not in the source; it adds questions the material does not support and repeats points. The list has the same question twice in different forms (online vs daytime places). Language: mostly natural, but "Ідеться про", "Причина в тому, що…" and "новоприбулим" are slightly stiff or translated. "Програма CUAET" is used correctly, though the post gives no explanation. Headline: one fact, but it presents the 300 figure as all Ukrainians losing classes (misleading), and "близько 300 українців… втратять" is a distortion. Story: the lede is wrongly framed as a Ukrainian-only story. The post does not lead with the broader fact (the agency cuts evening classes after an 18% grant fall) and ends with practical dates, which is good. The quote is in the right place. The "open questions" block weakens the ending and pads the post.

### headline-key-idea

**Федеральна компанія, що планує залізницю, пропонує власникам землі 2000 доларів за доступ**

«Я не хочу ваших 2000 доларів. Ця ферма в моїй родині вже 110 років», — каже Рут Кімбол, яка фермерує поблизу Маркдейла. Вона одна з власників землі в графстві Грей, які отримують нові листи від компанії Northline. У них компанія просить дозволити її бригадам обстежити ділянки для запланованої пасажирської залізниці Оуен-Саунд — Торонто. Кімбол листа не підписала.

Northline — федеральна компанія, яку створили, щоб спланувати й збудувати цю лінію. Вона пояснює, що польові дослідження потрібні, аби обрати маршрут. За доступ до землі компанія пропонує власникам 2000 доларів. Група мешканців Stop the Northline Route, яка виступає проти проєкту, стверджує, що деяким власникам пропонували до 8000 доларів.

Northline наголошує, що власники можуть відмовитися. За її словами, без письмового дозволу обстеження не проводитимуть. Якщо у власників є запитання, вони можуть зателефонувати до земельного офісу компанії.

Що можна зробити:
• Уважно прочитайте лист і випишіть, що саме компанія хоче робити на вашій землі.
• Перш ніж щось підписувати, покажіть лист юристові, який знається на земельних питаннях.
• Перед дзвінком до земельного офісу Northline запишіть свої запитання, а після розмови — дату й ім'я співрозмовника.
• Зберігайте всі листи від компанії та копії своїх відповідей, щоб підтвердити згоду чи відмову.

Judge: Accuracy: "до 8000 доларів" is a slight shift from "as much as $8,000" (fine), but the headline omits that this is for survey access by Northline and does not name the county or the rail line; "федеральна компанія" is vague. The lede says Kimball is "one of the owners" and that the letters are "new", which is faithful. The headline says the company "offers 2000 for access" but doesn't mention the key tension (owners can refuse, opposition). The headline is a natural sentence with no private name, which fits the editorial note, but it is generic and lacks the Grey County/farmers hook and the "to survey" purpose; it could mislead into thinking land is being bought. Language: mostly natural; "земельного офісу" is a calque of "land office"; "Stop the Northline Route" in Latin is acceptable as a group name but could be explained; "фермерує поблизу Маркдейла" is fine. Story: strong quote lede, but the "what next" ending is missing, since the post ends with advice instead. The advice list is generic and safe, but the lawyer advice and the record-keeping are not in the source (acceptable as general advice). Not stated: no phone number is invented, which is good. "Сторони" is not used. The headline doesn't say Grey County, so it is less useful to local readers.

