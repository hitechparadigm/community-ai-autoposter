# Evaluation results

2026-11-29 · model `claude-sonnet-5-5` · prompts `dfcba282` · 11/11 posts written · 1/1 bad sources held back · **6/12 passed every check** · 72 Claude calls · $0.79 ($0.071 per post)

| Check | Pass rate |
| --- | --- |
| facts | 100% |
| glossary | 100% |
| people | 100% |
| names_kept | 100% |
| language | 100% |
| form | 100% |
| reviewer | 100% |
| grounded | 100% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 3.82 |
| language | 3.91 |
| usefulness | 3.73 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/3/4 |
| rcmp-deepfake | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ucc-mentorship | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ircc-cuaet-pr | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| quebec-museum | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| cra-ccb-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 3/4/4 |
| health-canada-recall-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| guard-wrong-source | ✅ guard: held back | | | | | | | | |
| region-quebec-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 3/4/4 |

## Details

### min-wage-mb

**Манітоба з 1 жовтня підвищує мінімальну зарплату до 16,50 долара за годину**

Уряд Манітоби оголосив у вівторок, що з 1 жовтня мінімальна оплата праці в провінції зросте на 65 центів і становитиме 16,50 долара за годину.

Ставку прив'язано до рівня інфляції в провінції, як вимагає закон, ухвалений 2023 року. Міністр праці Деніел Моро (Daniel Moreau) повідомив на пресконференції у Вінніпезі, що мінімальну зарплату отримують близько 40 тисяч людей, переважно в роздрібній торгівлі та закладах харчування. За його словами, сім'ї й досі відчувають, як дорожчають продукти та оренда, тож зарплати мають іти в ногу з цінами.

Торгові палати Манітоби (Manitoba Chambers of Commerce) зауважили, що малий бізнес візьме ці витрати на себе, але попросили в наступні роки повідомляти роботодавців раніше. За словами палат, багато компаній і так платять більше за мінімальну ставку, щоб залучити персонал. У Манітобі ставка лишиться нижчою, ніж у Британській Колумбії, але вищою, ніж у Саскачевані.

Нову оплату роботодавці мають застосовувати до всіх годин, відпрацьованих з 1 жовтня, зокрема до годин студентів і працівників з неповною зайнятістю.

Judge: Accuracy: facts match the source. Minor shading: "Торгові палати Манітоби" renders a single organisation (Manitoba Chambers of Commerce) as plural "chambers"; "the group said" becomes "за словами палат". "Малий бізнес візьме ці витрати на себе" is OK. Source says "about 40,000 workers"; the post says "people", which is fine.
Language: Several unnatural phrases. "Мінімальна оплата праці" and "мінімальна зарплата" are used interchangeably. "Мінімальну зарплату отримують" is clumsy. "Нижчою, ніж... вищою, ніж" is acceptable but "нижчою за" is more literary. "Лишиться" is colloquial. "Нову оплату... застосовувати до годин" is awkward and bureaucratic. "Працівників з неповною зайнятістю" is a calque; better "працівників, які працюють неповний день". "Іти в ногу з цінами" is fine. The Chambers of Commerce should be named in the singular, e.g. "Торгово-промислова палата Манітоби".
Usefulness: Clear and complete on what changed and when. The headline is informative but generic and not about people. There is no explicit note of what it means for Ukrainian readers, such as workers or employers. Moderate padding with the business-group reaction.

### rcmp-deepfake

**Шахраї з дипфейк-відео виманили в мешканців Метро Ванкувера 2,3 млн доларів**

Канадська королівська кінна поліція (RCMP) попереджає про романтичні шахрайства, в яких зловмисники видають себе за інших людей за допомогою відео, створеного штучним інтелектом. Цього року про втрати повідомили 85 мешканців Метро Ванкувера. Загалом вони віддали шахраям 2,3 млн доларів.

Зазвичай аферисти знайомляться з жертвами в застосунках для знайомств або в соцмережах. Потім влаштовують короткі відеодзвінки, під час яких обличчя й голос підроблені. «Дзвінки виглядають справжніми, тому ці схеми й працюють», — каже сержантка Прія Сандху (Priya Sandhu) з відділу фінансових злочинів RCMP у Саррі (Surrey). Щойно жертва довіряє співрозмовнику, з'являється прохання про гроші: нібито на термінове лікування, через заблокований рахунок або для вигідної інвестиції.

Поліція називає тривожні ознаки: співрозмовник не може зустрітися наживо, дзвінок раптово уривається, коли його просять повернути голову, а ще він вимагає криптовалюту чи подарункові картки. Якщо ви вже надіслали гроші, негайно зверніться до банку, а також повідомте місцеву поліцію та Канадський антишахрайський центр (Canadian Anti-Fraud Centre).

Judge: Accuracy: the headline says scammers "виманили" the money, which is fine. But "Цього року про втрати повідомили 85 мешканців" and "віддали шахраям" are faithful. Minor slips: "Потім влаштовують" drops "in most cases", so it presents the pattern as universal. "Він вимагає" in the last paragraph also generalizes, because the source says "any request" and not a demand. The source says the sergeant said the calls are why the scams are "so effective"; "ці схеми й працюють" is a slight paraphrase of the quote, so it is not a literal quote. Language: mostly natural. "Аферисти" and "зловмисники" are used interchangeably, and "виглядають справжніми" is a bit calque-like. The quote rendering is loose. "Метро Ванкувера" is acceptable. Usefulness: clear, concrete headline and practical warning signs. The post has no separate "what to do" list, and the advice is folded into the last sentence. It doesn't say how people can report to the Anti-Fraud Centre. Could add what to do about the deepfake signs, for example asking someone to turn their head.

### ucc-mentorship

**В Едмонтоні 120 наставників допомагатимуть новоприбулим українцям з роботою і житлом**

Провінційна рада Конгресу українців Канади (КУК) в Альберті запустила в Едмонтоні програму наставництва для тих, хто приїхав до Канади за програмою CUAET. Новоприбулим допомагатимуть 120 волонтерів. Більшість із них — українські канадці, які працюють у кваліфікованих робітничих професіях, медицині та інженерії.

Наставник зустрічається зі своїм підопічним щонайменше двічі на місяць протягом шести місяців. Він допомагає шукати роботу, підтверджувати кваліфікацію, орендувати житло й заповнювати урядові форми. Програму фінансує приватний фонд Prairie Bridges Foundation із Калгарі: він виділив на неї 250 тисяч доларів на два роки.

Координаторка програми Галина Мороз (Halyna Moroz) пояснює: багато хто приїхав із міцним фахом, але не знає, як тут усе влаштовано, і ніхто цього не розповідає. За її словами, наставник заощаджує місяці проб і помилок.

Заявки від новоприбулих і від охочих стати наставниками приймають до 15 січня. Наступного року рада планує поширити програму й на Калгарі, якщо дозволить фінансування.

Judge: Accuracy: facts match the source (120 mentors, twice a month for six months, $250,000 over two years, Jan 15, Calgary expansion). Minor issues: "доларів" without specifying that they are Canadian dollars (the source only says $, so this is faithful, but it is ambiguous). The headline says 120 mentors will help with "роботою і житлом", which narrows the scope (the source also lists credentials and forms), but it is not wrong. The source says "pairs newcomers with 120 mentors", and "Newcomers will be helped by 120 volunteers" is consistent. Language: mostly natural. "кваліфікованих робітничих професіях" is a slightly clumsy rendering of "trades" (better: "у різних ремеслах/ робітничих спеціальностях"). "новоприбулим" is acceptable. The indirect speech of the coordinator's quote loses the vividness of the direct quote; "підопічний" is fine. Usefulness: clear and concise, with a deadline. It lacks a "how to apply" pointer (the source gives none, so this is acceptable). The headline is concrete and about people. The post does not say that the program is for Edmonton residents only, but it does say "в Едмонтоні".

### ircc-cuaet-pr

**Для українців з CUAET відкриють шлях до PR: до 10 000 заявок**

Міністерство імміграції, біженців і громадянства Канади (IRCC) відкриє окремий шлях до постійного резидентства (PR) для українців, які приїхали за програмою CUAET. Про це відомство повідомило в четвер. Прийом заявок почнеться 2 березня.

Міністерство розгляне до 10 000 заявок. Щоб подати заявку, потрібно мати щонайменше рік роботи на повну ставку в Канаді, здобутої вже після приїзду за CUAET. Також слід підтвердити знання мови: не нижче CLB 5 з англійської або NCLC 5 з французької. До заявки можна додати членів родини, які перебувають у Канаді. Той, хто подається поза Квебеком, має також планувати жити поза Квебеком: ця провінція сама відбирає іммігрантів.

Конгрес українців Канади (КУК) вітає рішення, але вважає ліміт замалим. За даними організації, з 2022 року за CUAET приїхали понад 300 000 українців, а десятки тисяч досі мають тимчасовий статус. Посібник із подання заявки та перелік документів міністерство імміграції Канади оприлюднить за два тижні до старту.

Judge: Accuracy: "розгляне до 10 000 заявок" slightly shifts the source's "accept up to 10,000 applications" (accept vs. review), a minor distortion. "Здобутої вже після приїзду" is fine. The source does not say "окремий шлях" (separate), but "new pathway" is covered. Language: "здобутої" agrees with "роботи" awkwardly (work experience gained, OK); "слід підтвердити знання мови" fine; "Той, хто подається" is slightly clumsy; "замалим" is colloquial; "Міністерство імміграції Канади" is used at first mention after the full name, which is fine. Usefulness: the headline is okay but is abstract and not about people. The post has no "what to do" guidance, such as checking eligibility or preparing a language test before March 2. It does not state which year March 2 falls in (the source gives no year). The final sentence is clear. Overall it is good, but not publishable unchanged.

### statcan-population

**Населення Канади зростає найповільніше з 2020-го: тимчасових резидентів поменшало на 65 тисяч**

Населення Канади у третьому кварталі зросло лише на 0,2 %. Для цього періоду це найнижчий приріст з 2020 року, повідомило Статистичне управління Канади (Statistics Canada). Станом на 1 жовтня в країні було 41,7 млн мешканців.

Зростання майже повністю забезпечили нові постійні резиденти. Кількість непостійних резидентів, до яких належать міжнародні студенти й тимчасові працівники, скоротилася на 65 тисяч. Це наслідок обмежень на видачу дозволів на навчання та змін у програмах тимчасової праці, які Оттава оголосила за останні два роки. Федеральний уряд хоче, щоб частка тимчасових резидентів у населенні зменшилася.

Найшвидше зростала Альберта — на 0,5 %. В Онтаріо та Британській Колумбії приріст був нижчим за 0,1 %. Економісти кажуть, що повільніше зростання може послабити тиск на орендну плату у великих містах, але водночас загострити нестачу працівників у медицині та будівництві.

Judge: Accuracy: mostly faithful. "Lowest since 2020" distorts slightly: the source says slowest pace "for that period since 2020" (the headline drops the third-quarter qualifier and could read as a general record low). "Найвищий/найнижчий" claims are otherwise OK. Source says "the provinces" – Alberta fastest among provinces; the post says "найшвидше зростала Альберта", omitting that this refers to provinces (minor). The source says the decline "follows" the caps; the post asserts it is a "наслідок" (causal claim stronger than the source). "Менше 0,1 %" is rendered correctly. Language: generally natural. Small issues: "поменшало" in the headline is colloquial; "Федеральний уряд хоче, щоб частка... зменшилася" is slightly stiff; "послабити тиск на орендну плату" is a bit calqued (better: "знизити тиск на ринок оренди"); "нестачу працівників" is OK. The glossary name for Statistics Canada is used correctly. Usefulness: reports what happened, but does not explain why it matters to Ukrainians in Canada (e.g. those on temporary status, students, workers). No audience angle; the headline is informative but about statistics rather than people; no what-to-do. Padding is minimal.

### akwesasne-policing

**Річку й траси біля Аквесасне патрулюватимуть разом: угода на 12 млн доларів**

Рада могавків Аквесасне (Mohawk Council of Akwesasne) і Провінційна поліція Онтаріо (OPP) уклали п'ятирічну угоду про поліцейську співпрацю на 12 млн доларів. Про це рада повідомила в понеділок.

Поліцейська служба могавків Аквесасне (Akwesasne Mohawk Police Service) і OPP спільно патрулюватимуть річку та шосе поблизу громади, яка лежить на кордонах Онтаріо, Квебеку та штату Нью-Йорк. Гроші підуть також на новий відділ поліції на острові Корнволл (Cornwall Island) і навчання восьми нових поліцейських.

Головна вождиня Лора Бенедикт (Laura Benedict) зазначила, що угода визнає поліцію могавків тими, хто першим реагує на події в громаді. «Наші поліцейські знають ці води й ці родини. Тепер вони матимуть ресурси для роботи», — сказала вона. У OPP уточнили, що влітку спільні патрулі зосередяться на боротьбі з контрабандою та безпеці на воді.

Judge: Accuracy: facts, numbers and names match the source. Minor: "Cornwall Island" rendered as "острів Корнволл" (the usual Ukrainian form would be Корнволл, so this is acceptable). "Grand Chief" as "Головна вождиня" is acceptable. The source says the OPP said patrols would focus on smuggling and boating safety "in the summer months"; the post says "влітку", which is fine. The source says "to the community", and the post's "Рада могавків Аквесасне" for Mohawk Council of Akwesasne is a reasonable rendering. Minor slip: the source says the money pays for training eight new officers, and the post follows it. The post says "Тепер вони матимуть ресурси" and the quote is faithful. The post renders "first responders" as "тими, хто першим реагує на події", which is slightly loose but fine. Language: mostly natural. "Поліцейська співпраця" and "відділ поліції" are slightly awkward, because "поліцейська дільниця" or "відділок" would be more natural for a station. "Головна вождиня" is slightly stiff. "Траси" in the headline vs "шосе" in the text is inconsistent. The headline's "уклали ... угоду про поліцейську співпрацю" adds "співпрацю" where the source says "policing agreement". Usefulness: it explains what happened, but says nothing about why it matters to Ukrainians in Canada. The headline is neutral and has no human angle. There is no context, such as why the border location matters. The English names in brackets are a heavy addition for a short item.

### quebec-museum

**У Монреалі відкриється оновлений музей сучасного мистецтва з виставкою харків'янки Катерини Лисенко**

Музей сучасного мистецтва Монреаля (Musée d'art contemporain de Montréal) у суботу знову відчиняє двері для відвідувачів. Ремонт будівлі на Place des Arts тривав чотири роки й коштував 40 млн доларів.

Виставкова площа збільшилася на 2000 квадратних метрів. З'явилися новий вхід з боку вулиці Сент-Катрін (Sainte-Catherine) і безкоштовна громадська тераса. Першої неділі кожного місяця вхід до музею буде вільний.

Першою в оновленому музеї покажуть виставку художниці Катерини Лисенко (Kateryna Lysenko). Вона народилася в Харкові, а з 1998 року живе в Монреалі. На виставці — 60 робіт, зокрема серія великих полотен, створених після поїздки до рідного міста у 2023 році.

«Я хотіла, щоб люди бачили Харків як місто світла, студентів і музики, а не лише як місце з новин», — сказала Лисенко на попередньому показі в четвер.

Виставка триватиме до 12 квітня.

Judge: Accuracy: "Added 2,000 sq m of gallery space" became "виставкова площа збільшилася на 2000 кв. м". This is acceptable. "Харків'янка" in the headline is a slight stretch, since she has lived in Montreal since 1998. The "$40-million" figure is rendered as "40 млн доларів" with no mention of Canadian dollars. This is a minor point and it follows the source. "Відкриється" in the headline and "відчиняє" in the text are fine.
Language: Fluent overall. "Вхід вільний" is fine. "Виставкова площа" is a slight reinterpretation of "gallery space". "Першою ... покажуть виставку" is slightly clumsy. "Сент-Катрін" is fine.
Usefulness: Clear and concise, with a Ukrainian angle. It gives no practical info such as address, hours or ticket price beyond the free Sundays. The headline is long and tells readers little about the exhibition's meaning. The post does not connect the exhibition to the Kharkiv theme or explain why it matters to Ukrainians in Canada, apart from the quote. The date of the opening (Saturday) is given without a calendar date, but the source gives none either.

### cra-ccb-tips

**Подайте декларацію до 30 квітня, щоб не втратити допомогу на дітей**

Агенція доходів Канади (CRA) нагадує: щоб без перерви отримувати канадську допомогу на дітей (CCB), обоє батьків мають подати податкову декларацію до 30 квітня. Це стосується й тих, хто минулого року не мав доходу.

Розмір допомоги щороку в липні перераховують за чистим доходом сім'ї за попередній рік. Якщо в CRA немає декларації від обох батьків, виплати припиняють у липні й відновлюють, щойно документ подадуть і опрацюють. Максимальна допомога на дитину до шести років нині становить 8157 доларів на рік.

Що можна зробити:
• Якщо ви ще не оформили CCB, подайте заяву через особистий кабінет CRA My Account, коли отримаєте номер соціального страхування (SIN).
• Заяву можна надіслати й поштою: заповніть форму RC66 разом із додатком RC66SCH, де запитують про статус резидента та доходи за межами Канади.
• Якщо маєте невисокий дохід, подайте декларацію безплатно в громадській податковій клініці, де працюють волонтери.
• Подайте декларації обох батьків завчасно й збережіть підтвердження, що їх прийняли.

Judge: Accuracy: the source says "2026 income tax return" filed by April 30, but the post omits the tax year. Source says "if CRA does not have a return for both parents" and "families must file"; the post says "обоє батьків мають подати", which is acceptable. The post says "Максимальна допомога на дитину до шести років" — the source says "maximum benefit for a child under six", so this is fine. The "відновлюють, щойно документ подадуть і опрацюють" is faithful. The "save confirmation" advice is general and safe. Minor: the source says "recalculated every July" (fine). The glossary is followed on first mention, though "канадська допомога на дітей (CCB)" appears in the lead in lowercase, which is fine. Language: mostly natural; "Агенція доходів Канади" is correct per glossary; "особистий кабінет CRA My Account" is acceptable; "безплатно" is acceptable; "нині" is fine; "Розмір допомоги ... перераховують" is okay but slightly bureaucratic; "Подайте декларації обох батьків завчасно" repeats the headline and the lead (padding). Usefulness: the headline is clear but generic, and does not name the people (newcomers or families). The step "apply after receiving SIN" is somewhat unclear for newcomers. The two filing tips partly repeat the lead. The community clinics tip is useful.

### health-canada-recall-tips

**У Канаді відкликали три партії дитячої суміші Maple Meadow через бактерію**

Міністерство охорони здоров'я Канади (Health Canada) попередило, що три партії сухої дитячої суміші Maple Meadow можуть містити бактерію Cronobacter. Йдеться про банки по 800 грамів із датою «найкраще до» у червні 2027 року. Їх продавали в продуктових магазинах і аптеках по всій країні. Коди партій надруковані на денці кожної банки.

Про випадки захворювання поки не повідомляли. Інфекція Cronobacter трапляється рідко, але для немовлят вона може бути серйозною, особливо для недоношених і дітей з ослабленим імунітетом. Її ознаки — гарячка, відмова від їжі, незвичний плач і сильна млявість.

Годувати дітей відкликаною сумішшю не можна. Банку варто повернути до магазину, де її купили, і отримати гроші. Якщо після суміші в дитини з'явилися симптоми, одразу телефонуйте лікареві або на номер 811.

Що можна зробити:
• Перегляньте суміш удома: на денці банки Maple Meadow на 800 г знайдіть код партії та дату «найкраще до». Якщо це червень 2027 року, не годуйте нею дитину.
• Відкладіть таку банку окремо від інших продуктів, щоб її випадково не відкрили, і віднесіть до крамниці, де купували, по гроші.
• Якщо дитина, яка пила цю суміш, занедужала, телефонуйте лікарю або на 811 і скажіть, що вона їла суміш Maple Meadow.
• Не знаєте, чим годувати дитину замість відкликаної суміші, — запитайте лікаря або фармацевта.

Judge: Accuracy: the checklist says that if the best-before date is June 2027 the formula should not be fed. The source says the recall covers three specific lots, and it does not say every 800 g can dated June 2027 is affected. The post never tells readers to check the lot code against the Health Canada notice. "Скажіть, що вона їла суміш Maple Meadow" is a small addition, but it is harmless. The rest matches the source: three lots, 800 g, June 2027, no illnesses reported, the symptoms, the refund, and 811.
Language: "Перегляньте суміш удома" is awkward. "Отримати гроші" and "по гроші" are colloquial. "Магазин" and "крамниця" are mixed in the same post. "Вона їла суміш" is wrong word choice, since a baby drinks formula ("пила"). "Повернути до магазину" would read better as "у магазин".
Usefulness: it is clear and has a concrete headline. The "what to do" list repeats much of the body text. It also does not say clearly that the lot code must be matched against the notice.

### region-quebec-story

**Суд Квебеку залишив обмеження на нові дозволи для субсидованих дитсадків**

Апеляційний суд Квебеку (Quebec Court of Appeal) підтримав правило провінції, яке обмежує кількість нових дозволів для субсидованих дитячих садків до 2000 на рік. Коаліція батьківських організацій оскаржила це обмеження, але програла.

Позивачі стверджували, що ліміт несправедливий щодо новоприбулих родин, які частіше стоять у черзі на місце. Троє суддів одностайно постановили, що провінція має право планувати розвиток мережі. Рішення оголосили в четвер. За даними міністерства у справах сімей, у черзі близько 33 тисяч дітей.

Адвокат коаліції Марк-Андре Трембле (Marc-André Tremblay) повідомив, що його клієнти розглядають можливість оскарження до Верховного суду Канади (Supreme Court of Canada). Подати скаргу можна протягом 60 днів.

Judge: Accuracy: "Позивачі" and "оскаржила" are fine, but the source says "rejecting a challenge", so this is faithful. Minor: "Подати скаргу можна протягом 60 днів" states the deadline as a general fact; the source only says the lawyer is considering an appeal within the 60-day deadline (small distortion, the start of the period isn't given). "Subsidized daycare permits" is rendered correctly. Language: mostly natural. "стоять у черзі на місце" is slightly awkward; "у черзі близько 33 тисяч дітей" is better as "на listі очікування" (the source says waiting list, so "у списку очікування" would be more accurate). "Залишив обмеження" in the headline is a bit loose for "upheld"; "підтримав/визнав законним" is better. Usefulness: the headline is dry and not about people. The post has no explanation of why it matters to Ukrainian newcomers in Canada (the source mentions newcomer families are more likely to be on waiting lists, but the post doesn't connect this to the audience). No practical context. The "Рішення оголосили в четвер" sentence is placed oddly between other facts.

### whole-story

**У Вінніпезі закривають вечірні курси англійської, куди ходять близько 300 українців**

Агенція Prairie Welcome Centre у Вінніпезі припинить вечірні курси англійської 31 березня. Федеральні кошти на підтримку новоприбулих тепер розподіляють інакше, і грант агенції цього року скоротився на 18%. Денні курси та семінари з пошуку роботи триватимуть.

Торік агенція допомагала приблизно 2400 новоприбулим. Близько 1100 із них приїхали з України за програмою CUAET, і приблизно 300 з цих українців ходять саме на вечірні заняття. Виконавча директорка агенції Лена Гарт (Lena Hart) каже, що на вечірні курси записувалися переважно ті, хто працює вдень. «Це люди з двома роботами й дітьми вдома. Саме їх ми втратимо», — сказала вона.

Студенти мають два варіанти. Можна перейти на онлайн-курс від провінції, який починається 7 квітня. Реєстрація на нього відкривається 3 березня. Або можна попросити внести себе до списку очікування на денні групи.

Judge: Accuracy: the headline and body say about 300 Ukrainians attend the evening classes. The source says about 300 of the 1,100 CUAET arrivals attend them. That is nearly the same, but it assumes all CUAET arrivals are Ukrainians. The source doesn't say that, and it doesn't give the total number of evening students. Other facts (31 March, 18%, 2,400, 1,100, 7 April, 3 March, the quote) match. The post omits that the grant cut is the reason, but it does state the cut. "Федеральні кошти ... розподіляють інакше" is fine. Language: mostly natural. Minor issues: "новоприбулим" used as a noun is slightly clumsy. "Студенти" is acceptable. "внести себе до списку очікування" is a bit bureaucratic. "курси англійської" would read better as "курси англійської мови". The glossary term is used correctly, but "програмою CUAET" is the glossary form, so it is fine. Usefulness: clear and useful, with the options and dates. It lacks a "what to do" list, and the headline is somewhat dry. Most of the post is solid and not padded.

