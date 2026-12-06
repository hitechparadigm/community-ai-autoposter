# Evaluation results

2026-12-06 · model `claude-sonnet-5-5` · prompts `189dd9a2` · 12/12 posts written · 1/1 bad sources held back · **2/13 passed every check** · 81 Claude calls · $1.09 ($0.091 per post)

| Check | Pass rate |
| --- | --- |
| facts | 100% |
| glossary | 100% |
| people | 100% |
| names_kept | 100% |
| language | 100% |
| form | 100% |
| reviewer | 92% |
| grounded | 100% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 4.25 |
| language | 4.00 |
| usefulness | 3.67 |
| headline | 3.08 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| rcmp-deepfake | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| ucc-mentorship | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ircc-cuaet-pr | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ✅ | 5/4/4 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| quebec-museum | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| cra-ccb-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| health-canada-recall-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| guard-wrong-source | ✅ guard: held back | | | | | | | | |
| region-quebec-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| headline-key-idea | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 3/4/3 |

## Details

### min-wage-mb

**Близько 40 тисяч працівників у Манітобі отримають підвищення мінімальної зарплати**

Уряд Манітоби оголосив у вівторок, що мінімальна погодинна ставка в провінції зросте на 65 центів і становитиме 16,50 долара. Нова оплата діятиме з 1 жовтня.

Підвищення прив'язане до рівня інфляції в провінції — цього вимагає закон, ухвалений 2023 року. За словами міністра праці Деніела Моро (Daniel Moreau), мінімальну зарплату отримують близько 40 тисяч працівників, здебільшого в роздрібній торгівлі та закладах харчування. Родини досі відчувають дорожнечу продуктів і оренди, пояснив він на прес-конференції у Вінніпезі, а підвищення дає змогу зарплатам не відставати від цін.

Роботодавці мають оновити оплату за всі відпрацьовані години з цієї дати, зокрема для студентів і працівників із неповною зайнятістю.

Торгово-промислова палата Манітоби (Manitoba Chambers of Commerce) зазначила, що малий бізнес візьме додаткові витрати на себе, але попросила в майбутньому повідомляти про зміни раніше. Багато її членів і так платять більше за мінімальну ставку, щоб залучити персонал.

Ставка в Манітобі залишиться нижчою, ніж у Британській Колумбії, але вищою, ніж у Саскачевані.

Judge: Accuracy: facts and numbers match the source. Minor slip: "Нова оплата діятиме з 1 жовтня" is fine, but "Торгово-промислова палата Манітоби" is a rendering of "Manitoba Chambers of Commerce" (which is a chambers network), so the name is slightly altered. Also the source says "most" of the ~40,000 are in retail and food service, and the post matches that. Language: mostly natural. Problems: "візьме додаткові витрати на себе" is a bit calque-like (better "покриє/покриватиме додаткові витрати"); "платять більше за мінімальну ставку" is wrong grammar (should be "більше, ніж мінімальна ставка" or "вище за мінімальну"); "відчувають дорожнечу" is okay. The "Деніела Моро" name is fine. Usefulness: clear and concise, but it doesn't say what this means for Ukrainians in Canada (for example, a worker should check their pay stub from Oct. 1). Headline: it is correct but a flat, neutral summary of the procedure. It doesn't carry the tension (the pay increase tied to inflation versus business asking for more notice) or a human reaction. It is also 11 words, within the limit. It says workers "отримають підвищення", which is slightly imprecise because the 40,000 are those currently on minimum wage.

### rcmp-deepfake

**Шахраї з дипфейк-відео виманили у жителів Великого Ванкувера 2,3 млн доларів**

Канадська королівська кінна поліція (RCMP) попереджає мешканців агломерації Великого Ванкувера про романтичні шахрайства, у яких аферисти видають себе за інших людей за допомогою відео, створеного штучним інтелектом.

З початку року про втрати повідомили 85 осіб. Разом вони віддали шахраям 2,3 млн доларів. Зазвичай аферист знайомиться з жертвою в застосунку для побачень або в соціальних мережах, а потім проводить короткі відеодзвінки. Обличчя й голос на них підмінені дипфейком, тому вигадана особа здається справжньою. Щойно довіра виникає, починаються прохання про гроші: нібито на термінове лікування, через заблокований банківський рахунок або для вигідного вкладення. Сержантка відділу фінансових злочинів RCMP у Сарреї (Surrey) Прія Сандху (Priya Sandhu) каже, що саме реалістичність дзвінків робить такі схеми дієвими.

Поліція радить остерігатися, якщо співрозмовник не може зустрітися наживо, обриває розмову, коли його просять повернути голову, або вимагає криптовалюту чи подарункові картки. Тим, хто вже переказав гроші, слід негайно звернутися до банку, а також повідомити місцеву поліцію і Канадський центр протидії шахрайству (Canadian Anti-Fraud Centre).

Judge: Accuracy: the headline says scammers "виманили" $2.3M, while the source says 85 people reported losing it. "Reported" is dropped, and the figure is only reported losses. The body is fine on this ("повідомили... віддали"). "Разом вони віддали" is acceptable. "Сержантка" is fine. Body: "нібито на термінове лікування" slightly reframes "medical emergency", which is acceptable. "Вигідного вкладення" adds "вигідного", which is not in the source ("investment opportunity"); minor embellishment.
Language: mostly natural. "Щойно довіра виникає" is slightly clumsy; "дієвими" is a bit stiff. "Агломерація Великого Ванкувера" is OK. "Канадський центр протидії шахрайству" is an unofficial translation of the Canadian Anti-Fraud Centre, though the English name is given. "Аферисти" and "шахраї" are used repeatedly.
Usefulness: it reports the facts and the warning signs but has no explicit "what to do" list or reason why it matters to Ukrainians in Canada. It is one dense paragraph, and the advice is only the source's. It is clear and has no padding.
Headline: it is 12 words and a bit flat. It states the amount and method but is a neutral summary with no human angle, and it overstates by implying that all of the $2.3M was confirmed as scammed from residents rather than reported. It is also longer than needed. Better: "Дипфейк-кохані з відео виманили в 85 жителів Ванкувера 2,3 млн доларів".

### ucc-mentorship

**В Едмонтоні 120 волонтерів-менторів допоможуть новоприбулим українцям освоїтися**

Альбертська провінційна рада Конгресу українців Канади (Ukrainian Canadian Congress, КУК) запустила в Едмонтоні програму наставництва для тих, хто приїхав до Канади за програмою CUAET. Ментори допомагають знайти роботу, підтвердити кваліфікацію, орендувати житло та заповнити урядові форми.

Волонтерів-наставників — 120. Здебільшого це канадські українці, які працюють у кваліфікованих робітничих професіях, медицині й інженерії. Ментор зустрічається з підопічним щонайменше двічі на місяць упродовж шести місяців. Програму на два роки фінансує приватний фонд Prairie Bridges Foundation з Калгарі: він виділив 250 тис. доларів.

«Багато хто приїхав із сильними навичками, але не знає, як тут усе працює, а пояснити нікому. Ментор заощаджує місяці проб і помилок», — каже координаторка програми Галина Мороз (Halyna Moroz).

Заявки від новоприбулих і від охочих стати менторами приймають до 15 січня. Якщо вистачить коштів, наступного року програму розширять на Калгарі.

Judge: Accuracy: the facts match the source. Two small points: "кваліфікованих робітничих професіях" is an interpretation of "trades", though an acceptable one, and "Альбертська провінційна рада" is fine. The statement that mentors "допомагають" is accurate. Language: it reads naturally. "Освоїтися" is slightly colloquial, "заощаджує місяці" is acceptable, and "до Канади за програмою CUAET" is fine. The glossary names are used correctly and woven into the sentence. The glossary form is "програма CUAET", and the post uses it, but it never spells out what CUAET is. That is permitted by the glossary. The phrase "канадські українці" is acceptable. Usefulness: clear and without padding, and it has the deadline. It lacks any practical "how to apply" detail, but the source gives none, so that is not an invention. Headline: it is a neutral summary that states the number and the procedure. It does not carry the tension or stakes, which are that skilled newcomers do not know how things work here and a mentor saves months. It is 11 words, which is within the limit. It would be stronger as, for example, "Newcomers with strong skills get mentors to save them months of trial and error".

### ircc-cuaet-pr

**Шлях до PR для українців екстреного в'їзду: КУК вважає ліміт замалим**

Міністерство імміграції, біженців і громадянства Канади (IRCC) відкриє новий шлях до постійного резидентства (PR) для українців, які приїхали за програмою CUAET. Про це відомство повідомило в четвер. Прийом заяв почнеться 2 березня, ліміт — до 10 000 заяв.

Заявники мають відпрацювати в Канаді щонайменше рік на повну ставку після приїзду за CUAET. Потрібен і мовний тест: не нижче CLB 5 з англійської або NCLC 5 з французької. До заяви можна включити членів родини, які живуть у Канаді. Той, хто подається поза Квебеком, має й планувати жити за межами провінції, бо Квебек сам відбирає кандидатів. Посібник і перелік документів міністерство імміграції опублікує за два тижні до старту.

Конгрес українців Канади (КУК) вітає рішення, але вважає ліміт замалим. З 2022 року за CUAET приїхали понад 300 000 українців. За словами КУК, десятки тисяч із них досі мають тимчасовий статус.

Failed checks: reviewer: Заголовок незрозумілий без контексту. «КУК» і «PR» у ньому нерозшифровані. «Українці екстреного в'їзду» — штучний вираз, а програму CUAET не названо. Не сказано, хто саме відкриває шлях (Канада). Варто пояснити, що Канада відкриває шлях до постійного проживання для українців, які приїхали за CUAET, а Конгрес українців Канади вважає ліміт у 10 000 заяв замалим. Довжина — до 12 слів.

Judge: Facts, numbers, dates and glossary names in the body match the source. Headline problems: "українців екстреного в'їзду" is an invented, awkward calque for CUAET arrivals and is unclear. The abbreviations PR and КУК are bare and not described, so a reader may not understand them. The cap-too-low tension is there, but the headline doesn't say who is affected (about 300,000 arrivals, 10,000 places). Language: the body is mostly natural. "Шлях до PR" is a slightly clipped, headline-style phrase. "вважає ліміт замалим" is acceptable but a little flat. Usefulness: clear and concise, but it does not spell out the gap between 10,000 places and 300,000 arrivals, which is the main stake for readers. It also gives no practical next step, such as watching for the guide two weeks before the 2 March opening.

### statcan-population

**Населення Канади зростає найповільніше з 2020 року, тимчасових мешканців поменшало**

Населення Канади за третій квартал зросло лише на 0,2 %. Це найнижчий для цього періоду показник з 2020 року, повідомило Статистичне управління Канади (Statistics Canada). Станом на 1 жовтня в країні налічувалося 41,7 млн жителів.

Зростання майже повністю забезпечили нові постійні резиденти. Кількість непостійних резидентів, до яких належать міжнародні студенти й тимчасові працівники, скоротилася на 65 тисяч. Це сталося після обмежень на дозволи на навчання та змін у програмах тимчасової праці, які федеральний уряд оголосив протягом двох останніх років. В Оттаві хочуть, щоб частка тимчасових мешканців у населенні зменшилася.

Найшвидше серед провінцій зростала Альберта — на 0,5 %. В Онтаріо та Британській Колумбії приріст не сягнув і 0,1 %. Економісти зазначають, що повільніше зростання може послабити тиск на орендну плату у великих містах. Водночас дефіцит працівників у медицині та будівництві може посилитися.

Judge: Accuracy: facts and numbers match the source. Minor slip: "в Оттаві хочуть" is fine, but "найнижчий для цього періоду показник з 2020 року" slightly changes "slowest pace for that period since 2020" (the source implies the slowest since 2020, which is close enough). The headline's "зростає найповільніше з 2020 року" drops the "third quarter / that period" qualifier, so it slightly overgeneralizes. "тимчасових мешканців поменшало" is vague; the source says non-permanent residents fell by 65,000. Language: mostly natural. "Непостійні резиденти" is a calque of "non-permanent residents" and "тимчасові мешканці" is used inconsistently with it. "Поменшало" is colloquial for a headline. "Дозволи на навчання" is acceptable but "дозволи на навчання (study permits)" is not explained. Glossary: Statistics Canada is given correctly. The PR term is not needed, though "нові постійні резиденти" is acceptable. Usefulness: it explains what happened and gives the economists' view, but it doesn't say why it matters to Ukrainians in Canada, such as those on temporary status (CUAET, work permits, students). It has no "what this means for you" angle. The final paragraph mixes regional data with the economists' view. Headline: it is a neutral summary of the statistics, not the key tension (fewer temporary residents vs. rents and labour shortages). It is 11 words, which is within the limit, and it is not misleading.

### akwesasne-policing

**Поліція могавків і OPP спільно патрулюватимуть річку й траси біля Аквесасне**

Рада могавків Аквесасне (Mohawk Council of Akwesasne) і Провінційна поліція Онтаріо (OPP) підписали п'ятирічну угоду на 12 млн доларів. Про це рада повідомила в понеділок. Громада Аквесасне розташована на межі Онтаріо, Квебеку та штату Нью-Йорк.

За угодою Поліцейська служба могавків Аквесасне (Akwesasne Mohawk Police Service) та OPP спільно патрулюватимуть річку й автотраси поблизу громади. Гроші також підуть на нове відділення поліції на острові Корнволл (Cornwall Island) і навчання восьми нових поліцейських. У OPP кажуть, що влітку патрулі зосередяться на боротьбі з контрабандою та безпеці на воді.

Велика вождиня Лора Бенедікт (Laura Benedict) наголосила, що угода визнає: саме поліція могавків першою реагує на виклики в громаді. «Наші поліцейські знають ці води й ці родини. Тепер у них є ресурси, щоб виконувати свою роботу», — сказала вона.

Judge: Accuracy: "Велика вождиня" is acceptable for Grand Chief, but "на межі Онтаріо, Квебеку та штату Нью-Йорк" is fine. The source says the community "straddles the borders", so this is fine. Minor slip: the source says the OPP said joint patrols would focus on smuggling and boating safety "in the summer months". The post matches this. The post says "Тепер у них є ресурси", but the source says "This gives them the resources", so this is close enough, though slightly changed in tense. The post does not mention that the money covers the new station and training "from the $12 million". It is fine overall, but the "Grand Chief" rendering "Велика вождиня" is non-standard. "Вождиня" is also unusual, and "Грендвождиня" or "головна вождиня" might be better.
Language: Mostly natural. "Автотраси" is slightly off, and "траси" in the headline is colloquial. "Наголосила, що угода визнає: саме поліція…" is a bit clumsy. Cornwall Island is correctly given as "острів Корнволл". "Корнволл" is the usual Ukrainian rendering of Cornwall, so it is fine. The glossary name for OPP is used correctly, but "Рада могавків Аквесасне" is acceptable.
Usefulness: The post reports what happened but does not say why it matters to Ukrainians in Canada, and it has no local angle. It is a neutral summary. The sentence about the location is placed oddly after the date.
Headline: Neutral procedural summary: it states what was signed, not the stakes or the reaction. It does not mention the money or the recognition of the Mohawk police as first responders. It is 11 words, which is within the limit. The OPP abbreviation is left undescribed, and a general reader may not know it. "Спільно патрулюватимуть" is fine.

### quebec-museum

**Харків як місто світла: оновлений монреальський музей відкривається виставкою художниці**

Музей сучасного мистецтва Монреаля (Musée d'art contemporain de Montréal) у суботу знову відчиняє двері для відвідувачів. Реконструкція будівлі на Place des Arts тривала чотири роки й коштувала 40 млн доларів.

Площа галерей збільшилася на 2000 квадратних метрів. З'явилися новий вхід з боку вулиці Сент-Катрін (Sainte-Catherine) і безкоштовна тераса, відкрита для всіх. Першої неділі кожного місяця вхід до музею вільний.

Першою в оновлених залах покажуть роботи художниці Катерини Лисенко (Kateryna Lysenko). Вона народилася в Харкові, а від 1998 року живе в Монреалі. На виставці — 60 творів, серед них серія великих полотен, написаних після її поїздки до рідного міста 2023 року. Експозиція працюватиме до 12 квітня.

На попередньому показі в четвер Лисенко розповіла, чого прагнула: «Я хотіла, щоб люди побачили Харків як місто світла, студентів і музики, а не лише як місце з новин».

Judge: Accuracy: facts, numbers and dates match the source. Minor issues: "40 млн доларів" leaves out that the figure is in Canadian dollars (the source only says "$40-million", so this is a small liberty). "Безкоштовна тераса, відкрита для всіх" is a slight embellishment of "free public terrace". "Знову відчиняє двері" is fine. "Першою ... покажуть" is a fair paraphrase of "opening exhibition".
Language: mostly natural. "Вхід вільний" and "попередній показ" are fine. "Лисенко розповіла, чого прагнула" is slightly stiff. "Музей сучасного мистецтва Монреаля" is a translation of the name, but the French name is given.
Usefulness: clear and concise, but it does not say why it matters to Ukrainians in Canada beyond the Kharkiv link. It gives no practical details such as ticket prices or the address beyond Place des Arts. The Kharkiv angle is correctly placed in the quote at the end.
Headline: it is about 11 words and has a human angle, but it is slightly awkward ("Харків як місто світла" reads as a fragment). It does not name the artist, and the key hook is the Kharkiv-born painter's wish to show Kharkiv as more than the news. It is a mix of two ideas and not a single sentence with a clear verb. It is acceptable but not sharp. The museum's name is not described in the headline. It could be sharper, for example by naming Lysenko and her aim.

### cra-ccb-tips

**Без декларації навіть за нульового доходу у липні зупинять допомогу на дітей**

Агенція доходів Канади (CRA) нагадала родинам: щоб канадська допомога на дітей (CCB) надходила без перерв, податкову декларацію треба подати до 30 квітня. Це стосується й тих, хто торік не мав доходу.

Розмір допомоги щороку в липні перераховують за чистим доходом родини за попередній рік. Якщо агенція не має декларацій від обох батьків, виплати зупиняються, доки їх не подадуть і не опрацюють. Для дитини віком до шести років максимальна допомога становить 8157 доларів на рік.

Що можна зробити:
• Ще не оформили CCB? Подайте заяву через CRA My Account, щойно отримаєте номер соціального страхування (SIN).
• Можна подати заяву поштою: заповніть форму RC66 разом із RC66SCH, де питають про статус резидента та доходи за межами Канади.
• Маєте невисокий дохід — подайте декларацію безкоштовно через громадські податкові клініки, де допомагають волонтери.

Judge: Facts, numbers, form names and the April 30 deadline match the source. Glossary names are used correctly on first mention. The headline is 12 words and states the stakes, but it is a little flat and states the stop as certain when it only applies if no return is filed. The post leaves out that the target audience is newcomers, and the "Що можна зробити" list has no tip on filing the return itself. "Громадські податкові клініки" is acceptable but slightly literal. Overall the post is clean and close to publishable.

### health-canada-recall-tips

**Батькам радять не годувати малюків сумішшю Maple Meadow: можлива бактерія**

Міністерство охорони здоров'я Канади (Health Canada) попередило, що три партії сухої дитячої суміші Maple Meadow можуть бути забруднені бактерією Cronobacter. Банки по 800 грамів продавали в продуктових крамницях і аптеках по всій країні. Термін придатності — червень 2027 року. Коди партій надруковані на денці кожної банки.

Про випадки захворювання не повідомляли. Інфекція Cronobacter трапляється рідко, але становить серйозну небезпеку для новонароджених, особливо для недоношених дітей і малюків з ослабленим імунітетом. Її ознаки — гарячка, відмова від їжі, незвичний плач і сильна млявість.

Годувати дітей цією сумішшю не можна. Банку варто повернути в магазин, де її купили, і отримати гроші назад. Якщо після суміші в малюка з'явилися такі симптоми, треба негайно звернутися до лікаря або зателефонувати на номер 811.

Що можна зробити:
• Огляньте денце банки Maple Meadow на 800 г: знайдіть код партії й термін придатності та порівняйте їх з даними у повідомленні про відкликання.
• Поставте банку з відкликаної партії окремо від іншої суміші, щоб її випадково не використали, доки не віднесете її до магазину.
• Якщо вдома не лишилося іншої суміші, запитайте лікаря чи фармацевта, чим безпечно замінити її для малюка.
• Якщо дитина пила цю суміш і в неї гарячка, млявість чи відмова від їжі, негайно зверніться до лікаря або на 811 і назвіть марку суміші.

Judge: Accuracy: the facts match, but there are two small additions. "Термін придатності — червень 2027" is stated as one date for all the cans, while the source says best-before dates in June 2027. "Повідомлення про відкликання" is referred to as if the reader can find it, but the source gives no link or place for it. The advice to "name the formula brand" when calling 811 is generic and harmless. "Міністерство охорони здоров'я Канади (Health Canada)" matches the glossary.
Language: mostly natural. "Термін придатності" is a slightly loose rendering of "best-before" (better "вжити до"/"найкраще вжити до"). "Годувати дітей цією сумішшю не можна" is slightly stronger than the source's "should not". "Крамниця" is acceptable.
Usefulness: clear and practical, with no padding. The first "Що можна зробити" bullet partly repeats the body text. The post never says which lot codes are affected, but the source doesn't either. The advice to ask a doctor about a substitute is safe.
Headline: it is a neutral summary of the notice rather than the stakes. It has 9 words, which is within the limit. "Maple Meadow" is left bare without saying it is an infant formula brand, though "сумішшю" gives a hint. It could mention the three lots, the recall, or that the product was sold across Canada. "Радять" is softer than the recall itself, because "відкликали" is the key fact.

### region-quebec-story

**Суд Квебеку залишив ліміт на нові субсидовані садки попри скаргу батьків**

Апеляційний суд Квебеку підтримав правило, за яким провінція видає не більше 2000 нових дозволів на субсидовані дитячі садки на рік. Скаргу подала коаліція батьківських організацій. Вона стверджувала, що обмеження несправедливе щодо новоприбулих сімей, бо саме вони частіше перебувають у списках очікування.

Троє суддів одностайно визнали, що провінція має право планувати розвиток мережі садків. Рішення оприлюднили в четвер. За даними міністерства у справах сімей, на місце в садку чекають близько 33 тисяч дітей.

Юрист коаліції Марк-Андре Трамбле (Marc-André Tremblay) повідомив, що його клієнти розглядають можливість оскаржити рішення у Верховному суді Канади (Supreme Court of Canada). На це в них є 60 днів.

Judge: Facts match the source (2,000 permits a year, 3-0 ruling, Thursday, about 33,000 children, 60 days). Language: "скаргу" is a weak word for a court challenge (позов or оскарження fits better). "Юрист" could be "адвокат". The English original in brackets after "Верховному суді Канади" is unnecessary. Usefulness: the post never says outright what this means for newcomer families on waiting lists. It mentions the newcomer argument, but the 33,000 waiting-list figure is not tied to the ruling. Headline: correct and within 12 words, but it reads as a procedural summary. It does not bring out the stakes, which are the 33,000 children waiting and the newcomer families. It also says "Суд Квебеку" when the ruling came from the Court of Appeal.

### whole-story

**Вінніпезька агенція закриває вечірні курси англійської: їх відвідують 300 українців**

Агенція Prairie Welcome Centre у Вінніпезі завершить вечірні курси англійської 31 березня. Цьогоріч її грант скоротили на 18 %, бо федеральна влада змінила розподіл коштів на допомогу новоприбулим. Денні заняття та семінари з пошуку роботи тривають.

Торік агенція обслужила близько 2400 новоприбулих. Приблизно 1100 із них приїхали з України за програмою CUAET, а близько 300 — ходять саме на вечірні курси. Виконавча директорка агенції Лена Гарт (Lena Hart) каже, що ці заняття обирали переважно ті, хто працює вдень. «Це люди, які мають дві роботи й дітей удома. Саме їх ми й втратимо», — зазначила вона.

Постраждалим слухачам пропонують два варіанти. Перший — онлайн-курс від провінції, який стартує 7 квітня; реєстрація відкриється 3 березня. Другий — записатися до списку очікування на денні групи.

Judge: Facts, numbers and dates match the source, and the glossary term is used correctly. Headline: it is a fairly neutral statement of the closure and a number. It leaves out the human stake, which is that students with two jobs and children will be lost, and it doesn't say why this happens. "300 українців" is also compressed: the source says about 300 of the 1,100 CUAET arrivals attend the evening classes. Language: it is mostly natural. "обслужила" is slightly bureaucratic, and "Постраждалим слухачам" is a bit stiff. Usefulness: it is clear and concise and gives both options with dates. It doesn't say that evening students may be left without any class they can attend, and it has no practical next step beyond the source's two options.

### headline-key-idea

**«Не хочу ваших 2000 доларів»: фермерка не підписала лист від будівників залізниці**

Власники землі в графстві Грей (Grey County) отримують нові листи від федеральної компанії Northline. Вона має спланувати і збудувати пасажирську залізницю Оуен-Саунд (Owen Sound) — Торонто. Компанія просить пустити на ділянки геодезистів і пропонує 2000 доларів за доступ. За її словами, польові дослідження потрібні, щоб обрати маршрут.

Група мешканців Stop the Northline Route, яка виступає проти проєкту, стверджує, що деяким власникам пропонували до 8000 доларів. Фермерка Рут Кімбол (Ruth Kimball) з околиць Маркдейла (Markdale) листа не підписала. «Мені не потрібні ваші 2000 доларів. Ця ферма в нашій родині вже 110 років», — каже вона.

У Northline наголошують, що власники можуть відмовитися, а без письмової згоди обстежень не проводитимуть. З питаннями можна телефонувати до земельного офісу компанії.

Що можна зробити:
• Не хочете пускати геодезистів — просто не підписуйте дозвіл і збережіть листа.
• Не підписуйте одразу: уважно прочитайте умови доступу до ділянки.
• Незрозумілі пункти уточніть у земельному офісі Northline, перш ніж ухвалити рішення.
• Перед підписанням порадьтеся з юристом і збережіть копії всіх листів та документів.

Judge: Accuracy: "as much as $8,000" became "до 8000" (fine), but "пропонували до 8000" is okay. The headline says the farmer "did not sign a letter", while the source says she has not signed the access permission, not a letter. Mild distortion. The post says Northline "must plan and build" (source: created to plan and build), fine. "Геодезисти" is a slight interpretation of "survey crews", acceptable. Headline: the Northline name is not used, but "будівники залізниці" is vague and it focuses on one farmer rather than owners refusing the money. It is 11 words, but flat and slightly imprecise. It does not name the county or say the line is being proposed. Also the post says the company "has to" build the line, although the project is only proposed. Language: mostly natural. "Не хочете пускати геодезистів — просто не підписуйте" is fine, but "Мені не потрібні ваші" is a looser rendering of the quote. "Земельний офіс" is a calque of "land office". Usefulness: the what-to-do list is repetitive. Points 1, 2 and 4 overlap on not signing and keeping the letter. The advice to consult a lawyer is safe and general. The lack of a phone number is correct, since the source has none. Overall it is a bit padded, and the phrase "нові листи" lacks context on why it matters to Ukrainians in Canada.

