# Evaluation results

2026-12-23 · model `claude-sonnet-5-5` · prompts `ac6ed527` · 12/12 posts written · 1/1 bad sources held back · **3/13 passed every check** · 144 Claude calls · $2.15 ($0.179 per post)

| Check | Pass rate |
| --- | --- |
| facts | 83% |
| glossary | 100% |
| people | 42% |
| names_kept | 92% |
| language | 100% |
| form | 100% |
| reviewer | 100% |
| grounded | 100% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 3.92 |
| language | 4.00 |
| usefulness | 3.58 |
| headline | 3.42 |
| story | 3.25 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min-wage-mb | ✅ | ✅ | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| rcmp-deepfake | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ucc-mentorship | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| ircc-cuaet-pr | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 3/4/3 |
| akwesasne-policing | ❌ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | 3/4/3 |
| quebec-museum | ❌ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| cra-ccb-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 5/4/4 |
| health-canada-recall-tips | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| guard-wrong-source | ✅ guard: held back | | | | | | | | |
| region-quebec-story | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| whole-story | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |
| headline-key-idea | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/4 |

## Details

### min-wage-mb

**Мінімальна зарплата в Манітобі зросте до 16,50 долара на годину**

Нова ставка почне діяти 1 жовтня, повідомив у вівторок уряд провінції. Це на 65 центів більше, ніж зараз. Мінімальна зарплата зростає автоматично, бо за законом вона прив'язана до інфляції.

Міністр праці Деніел Моро розповів на пресконференції у Вінніпезі, що мінімальну зарплату отримують близько 40 тисяч працівників. Здебільшого вони працюють у магазинах і закладах харчування. За словами міністра, родинам і досі нелегко платити за продукти та житло, а підвищення допоможе зарплатам не відставати від цін.

У Торгово-промисловій палаті Манітоби зазначили, що малому бізнесу доведеться самому покривати нові витрати. Тому палата просить уряд у наступні роки попереджати роботодавців заздалегідь. Багато компаній, які до неї входять, і так платять більше за мінімальну ставку, щоб залучити працівників.

Роботодавці мають платити за новою ставкою за всі відпрацьовані години. Це стосується і студентів, і тих, хто працює неповний день. Мінімальна зарплата в Манітобі залишається нижчою, ніж у Британській Колумбії, але вищою, ніж у Саскачевані.

Failed checks: people: no original name in brackets: Daniel Moreau; names_kept: translated: Manitoba Chambers of Commerce

Judge: Accuracy: mostly faithful. Minor slips: "Торгово-промислова палата Манітоби" is a rendering of "Manitoba Chambers of Commerce", which is a plural body and arguably a federation, so it is a small naming issue. "Це на 65 центів більше, ніж зараз" is fine. "Автоматично" is a slight inference from "tied to inflation as required by legislation", but it is reasonable. "Палата просить ... попереджати заздалегідь" is faithful. The chamber said "many members already pay above the minimum", and the post says "багато компаній" with "більше за мінімальну ставку", which is awkward. Language: "платять більше за мінімальну ставку" should be "вищу за мінімальну". "Закладах харчування" is a bit stiff. "Пресконференція" should be "прес-конференція". "Вінніпезі" is fine. The quote is paraphrased smoothly. Headline: natural, one fact, no name. It could be more concrete, for example by saying who gets the raise or giving the date. Story: the lede is the headline restated, and the second paragraph is a correct retelling. The date and the "who it affects" detail come after the lede. The employer paragraph, which matters most to readers, is at the end. The post has no direct quote, and it ends on a comparison with other provinces instead of what is next. It is a correct retelling but not strongly shaped. The Ukrainian-Canadian angle, such as what workers should check on their pay, is not developed, which is honest but leaves the post thin on usefulness.

### rcmp-deepfake

**Шахраї виманили в жителів Великого Ванкувера 2,3 млн доларів через любовні афери**

Цього року на любовні афери натрапили 85 мешканців Великого Ванкувера, які втратили загалом 2,3 млн доларів, повідомила Канадська королівська кінна поліція (RCMP). Шахраї видають себе за реальних людей: під час відеодзвінків вони підміняють обличчя й голос за допомогою штучного інтелекту. Така технологія називається дипфейк.

Здебільшого шахрай знайомиться з жертвою в застосунку для побачень або в соціальних мережах, а потім влаштовує короткі відеодзвінки. Через підроблені обличчя й голос вигадана особа здається справжньою.

Коли жертва починає довіряти, шахрай просить гроші. Він каже, що йому терміново потрібне лікування, що банк заблокував рахунок або що є вигідна інвестиція.

Дзвінки виглядають справжніми, і саме тому люди так часто вірять шахраям, пояснила сержантка Прія Сандху з відділу фінансових злочинів RCMP у Саррі.

Поліція називає кілька ознак обману:
— партнер не може зустрітися наживо;
— дзвінок раптово уривається, коли попросити повернути голову;
— від вас просять криптовалюту або подарункові картки.

Якщо ви вже надіслали гроші, одразу зв'яжіться з банком. Також повідомте місцеву поліцію та Канадський антишахрайський центр.

Failed checks: people: no original name in brackets: Priya Sandhu

Judge: Accuracy: the source says "in most cases"; the post's "здебільшого" is fine. Small slips: "виманили" and "натрапили" shade the meaning, since victims reported losing money. "Йому терміново потрібне лікування" narrows "a medical emergency". The source says "so far this year", so "цього року" is acceptable. The source doesn't say the scammer is male ("він"), so that is a minor assumption. "Люди так часто вірять шахраям" is a paraphrase of the quote, not a faithful rendering. Language: mostly natural. "Натрапили на афери" is slightly odd. The sentence "Така технологія називається дипфейк" is a bit textbook-like. Headline: it is one fact and mostly natural. But "виманили в жителів" is awkward, and "любовні афери" is a bit calqued. It does not mention the RCMP warning or the AI/deepfake angle, which is the news. Story: the lede is a number, which is good. But the post is a straightforward retelling. The key quote is paraphrased and placed mid-story. It ends with advice, which is acceptable, but nothing says what happens next. The headline and lede miss the deepfake hook. The glossary name is used correctly.

### ucc-mentorship

**В Едмонтоні запустили програму наставництва для українців**

Українцям, які приїхали до Едмонтона за програмою CUAET, допомагатимуть облаштуватися 120 наставників-волонтерів. Програму започаткувала провінційна рада Альберти Конгресу українців Канади (КУК).

Більшість волонтерів — українські канадці, які працюють у кваліфікованих робітничих професіях, медицині та інженерії. Наставник зустрічатиметься зі своїм підопічним щонайменше двічі на місяць упродовж шести місяців.

Волонтери допоможуть шукати роботу, підтвердити освіту й кваліфікацію, орендувати житло та заповнювати урядові форми.

Багато хто приїхав із добрим фахом, але не знає, як тут усе влаштовано, а підказати нікому, каже координаторка програми Галина Мороз. За її словами, з наставником не доведеться місяцями вчитися на власних помилках.

Гроші на програму дає приватний фонд із Калгарі Prairie Bridges Foundation. Він пообіцяв 250 тисяч доларів на два роки.

Заявки приймають до 15 січня — і від новоприбулих, і від охочих стати наставниками. Якщо вистачить коштів, наступного року рада планує запустити програму і в Калгарі.

Failed checks: people: no original name in brackets: Halyna Moroz

Judge: Accuracy: mostly faithful. Minor issues: "приїхали до Едмонтона" — the source says they came to Canada, not to Edmonton. "Кваліфікованих робітничих професіях" is a loose rendering of "trades". The quote is turned into paraphrase, which is acceptable, but "підказати нікому" is slightly softened and the "months of trial and error" claim is attributed as her words (OK). The foundation is "Prairie Bridges Foundation" with no Ukrainian rendering, which is fine. The ending (Calgary, if funding allows) is fine.
Language: fairly natural. "Гроші на програму дає" is slightly colloquial. "Урядові форми" and "заповнювати" are acceptable. The "CUAET" glossary form "за програмою CUAET" is used correctly; КУК is given correctly, but "Конгрес українців Канади" is placed in a separate sentence from the program name, which is fine.
Usefulness: clear, with the deadline and what mentors do. It lacks how to apply, but the source gives none, so nothing is invented. Mild padding is absent.
Headline: natural, one fact, no private name. It is a bit generic and says "для українців" rather than naming the CUAET newcomers. It is not especially compelling and gives no number or person.
Story: the lede is a standard summary of the facts and doesn't open with a strong human hook, such as the quote or the 120 mentors. The quote that carries the story is paraphrased and buried mid-text. The deadline is placed last, although it is the most actionable item for readers. It is a correct retelling, not a strong newsroom piece.

### ircc-cuaet-pr

**Українці, які приїхали до Канади за програмою CUAET, зможуть отримати постійне резидентство**

З 2 березня Канада прийматиме заявки на постійне резидентство (PR) від українців, які приїхали за програмою CUAET. Про це в четвер повідомило міністерство імміграції, біженців і громадянства Канади (IRCC). Загалом приймуть до 10 000 заявок.

Щоб податися, треба пропрацювати в Канаді на повну ставку щонайменше рік, причому вже після приїзду за CUAET. Ще потрібно скласти мовний тест: не нижче CLB 5 з англійської або NCLC 5 з французької.

Членів родини, які перебувають у Канаді, можна включити в ту саму заявку. Квебек відбирає іммігрантів самостійно. Тому ті, хто подається поза Квебеком, мають і планувати жити поза ним.

За два тижні до початку прийому міністерство імміграції Канади опублікує путівник для заявників і перелік потрібних документів.

Конгрес українців Канади (КУК) привітав це рішення, але вважає, що 10 000 заявок — це замало. Від 2022 року за CUAET приїхали понад 300 000 українців. За даними КУК, десятки тисяч із них досі живуть у Канаді з тимчасовим статусом.

Що поки невідомо:
▪️ Що робити тим, хто ще не пропрацював повний рік або не має потрібного рівня мови, якщо 10 000 місць закінчаться?
▪️ Як рахуватимуть заявки: родина в одній заявці — це одне місце чи кілька?
▪️ Які саме вимоги будуть у путівнику та переліку документів?
▪️ Чи зможуть отримати PR якось інакше десятки тисяч людей, яким не вистачить місця в програмі?

Judge: Accuracy: the facts and numbers match the source. Two small problems. The added "Тому" makes a causal link between Quebec's own selection and the residence requirement, and the source doesn't state that link. The 300,000 figure is given as plain fact, but the source may attribute it to the congress. The "Що поки невідомо" questions go beyond the source. The question about how family applications are counted is pure speculation. The last question assumes tens of thousands will miss out, which the source doesn't say.
Language: mostly natural. "Путівник" for the application guide is a stiff calque, and "посібник" or "інструкція" would be better. "Мають і планувати жити поза ним" is clumsy. The PR, CLB and NCLC abbreviations are acceptable under the glossary.
Usefulness: the post gives the dates, the requirements and the cap. It has no clear next step, such as checking eligibility or waiting for the guide two weeks before 2 March. The unknowns list repeats itself: the first and last questions are about the same thing.
Headline: the headline is long and promises too much. It says Ukrainians "зможуть отримати" PR, but only up to 10,000 applications will be accepted, and only from people who meet the work and language conditions. The cap is the key detail and is missing.
Story: the lede is a plain retelling and doesn't lead with the cap or what changes for people. The congress criticism is placed late. The post ends on a list of open questions instead of what happens next, such as the guide being published two weeks before opening.

### statcan-population

**Населення Канади майже перестало зростати**

У третьому кварталі населення Канади збільшилося лише на 0,2 %. Для цього періоду це найповільніший приріст з 2020 року, повідомило Статистичне управління Канади (Statistics Canada).

Станом на 1 жовтня в країні жили 41,7 млн людей. Населення зросло майже виключно завдяки новим постійним резидентам. А от тимчасових резидентів, зокрема іноземних студентів і тимчасових працівників, стало на 65 тисяч менше.

Це сталося після того, як федеральний уряд за останні два роки обмежив кількість дозволів на навчання і змінив програми тимчасової праці. В Оттаві кажуть, що хочуть зменшити частку тимчасових резидентів у населенні.

Економісти зазначають: якщо населення зростатиме повільніше, оренда житла у великих містах може дорожчати не так швидко. Водночас лікарням і будівельним компаніям може ще більше бракувати працівників.

Серед провінцій найшвидше зростало населення Альберти — на 0,5 %. В Онтаріо і Британській Колумбії приріст був менший за 0,1 %.

Judge: Headline overstates: "майже перестало зростати" is not in the source. The population still grew 0.2% in the quarter, and that was the slowest Q3 pace since 2020. This is a distortion and exaggeration. "Лікарням і будівельним компаніям" narrows "health care and construction" (sectors) to hospitals and companies, a small embellishment. The lede is a plain retelling with no concrete hook. The post never says why this matters to Ukrainians in Canada, for example temporary residents or students. The source's "Wednesday" is dropped, which is minor. "Постійних резидентів" is used without the glossary form "постійне резидентство (PR)", which is a possible glossary issue. The ending is just a provincial breakdown, with nothing on what comes next. The language is mostly natural and fluent.

### akwesasne-policing

**Поліція Аквесасне й Онтаріо разом патрулюватиме річку та шосе**

Рада могавків Аквесасне та Провінційна поліція Онтаріо (OPP) підписали угоду на п'ять років і 12 мільйонів доларів. Про це рада повідомила в понеділок. Тепер поліція Аквесасне й OPP спільно патрулюватимуть річку та шосе поблизу громади, яка лежить на межі Онтаріо, Квебеку та штату Нью-Йорк.

В OPP кажуть, що патрульні насамперед боротимуться з контрабандою, а влітку ще й дбатимуть про безпеку на воді.

За ці гроші також облаштують новий відділок поліції на острові Корнуолл і навчать вісьмох нових поліцейських.

Велика вождиня Лора Бенедикт каже, що угода визнає: саме поліція могавків першою приїжджає на виклики в громаді. «Наші поліцейські знають ці води й ці родини. Тепер вони матимуть ресурси, щоб робити свою справу», — сказала вона.

Failed checks: facts: missing: 12 млн; people: no original name in brackets: Laura Benedict

Judge: Accuracy: the source says "Mohawk Council of Akwesasne" and "Akwesasne Mohawk Police Service". The post's headline says "Поліція Аквесасне й Онтаріо", which blurs OPP (provincial police) into "Онтаріо" and drops "Mohawk". The body says "поліція Аквесасне", also without Mohawk. "Grand Chief" is rendered "Велика вождиня", which is acceptable, though "Грендчіф" is also possible. The quote is faithful, and "first responders" became "першою приїжджає на виклики", a slight paraphrase. "Тепер" implies the patrols start now, but the source gives no start date. "Облаштують" a new station is fine. "Дбатимуть про безпеку на воді" is fine. Language: mostly natural. "Патрульні боротимуться" is slightly odd, since the source speaks of focus rather than fighting. "Велика вождиня" is awkward. The lede is a dry statement of the signing and doesn't use the quote or the human angle. Usefulness: it says what happened but not why it matters to Ukrainians in Canada, which is acceptable if left unforced. Nothing on what comes next. Headline: it is one fact, but it is vague ("Онтаріо" instead of OPP) and flat. Story: it is a correct retelling in source order. The lede is bureaucratic, the money details come late, and the ending is a quote, not a look ahead. The glossary is followed: OPP is given as "Провінційна поліція Онтаріо (OPP)", and "могавки" is used.

### quebec-museum

**Музей сучасного мистецтва Монреаля відкриється виставкою художниці з Харкова**

Музей сучасного мистецтва Монреаля знову прийматиме відвідувачів із суботи. Його будівлю на Place des Arts перебудовували чотири роки, і це коштувало 40 млн доларів.

Тепер музей став просторішим: у ньому додалося 2000 квадратних метрів залів і з'явився новий вхід з боку вулиці Сент-Катрін. Є й громадська тераса, куди можна зайти безкоштовно. А в першу неділю кожного місяця безкоштовним буде вхід і до самого музею.

Першою в оновленому музеї покажуть виставку живописниці Катерини Лисенко. Вона народилася в Харкові, а з 1998 року живе в Монреалі. На виставці представлено 60 робіт. Серед них — серія великих полотен, які художниця написала після поїздки до рідного міста 2023 року.

На попередньому показі в четвер Лисенко розповіла, яким хоче показати Харків:

«Я хотіла, щоб люди побачили Харків містом світла, студентів і музики, а не лише місцем із новин».

Виставка триватиме до 12 квітня.

Failed checks: facts: missing: \(musée d'art contemporain de montréal\); people: no original name in brackets: Kateryna Lysenko

Judge: Accuracy: facts, numbers and dates match. Small slips: "Катерина Лисенко" is a transliteration the source doesn't give (it says Kateryna, so Катерина is a guess, though a standard one). "Прийматиме відвідувачів із суботи" is fine. "Живописниця" is fine. The source says the terrace is free and public, and the post says the same. The source gives no year for the closing date, and the post doesn't invent one.

Language: mostly natural. "Прийматиме відвідувачів" and "це коштувало 40 млн доларів" are a bit stiff. "Сент-Катрін" is acceptable. The source doesn't say the dollars are Canadian. "Місцем із новин" is a literal rendering of the quote. "Музей став просторішим" reads well.

Headline: one natural sentence with one fact, and no private person's name. But "відкриється виставкою" is slightly awkward, because the main news is the reopening after the renovation. The headline leaves out the $40 million and the four years. The museum reopens on Saturday, so the tense is fine.

Usefulness and story: the lede is a retelling of the article, not a strong opening. The post doesn't say why this matters to Ukrainians in Canada beyond the Kharkiv angle, and it never makes that connection explicit. The strongest hook, a Kharkiv-born artist's show, comes only in the third paragraph. The quote is placed well, but the ending is only the closing date, which is acceptable. The post doesn't give the museum's address or ticket prices, because the source doesn't either.

### cra-ccb-tips

**Без податкової декларації родини з липня не отримуватимуть допомогу на дітей**

Подати декларацію треба до 30 квітня, навіть якщо торік ви не мали доходу, нагадує Агенція доходів Канади (CRA). Інакше в липні родина перестане отримувати канадську допомогу на дітей (CCB).

Щороку в липні агенція заново визначає суму допомоги. Вона залежить від чистого доходу родини за попередній рік, тому декларації мають подати обоє батьків. Якщо хоча б однієї бракує, виплати припиняються. Їх відновлять, коли декларацію подадуть і агенція її обробить. На дитину до шести років зараз можна отримати щонайбільше 8157 доларів на рік.

Новоприбулі, які ще не оформили допомогу, спершу мають отримати номер соціального страхування (SIN). Після цього заявку можна подати в особистому кабінеті CRA My Account. Інший спосіб — надіслати поштою форми RC66 і RC66SCH. Родинам із невисоким доходом безкоштовно подати декларацію допоможуть волонтерські податкові клініки.

Що можна зробити:
• Перевірте, чи подали декларацію обоє батьків. Якщо ні, зробіть це до 30 квітня, щоб виплати в липні не припинилися.
• Ви нещодавно приїхали і ще не просили CCB? Отримайте номер SIN і подайте заявку в CRA My Account.
• Якщо подаєте заявку поштою, разом із формою RC66 заповніть RC66SCH. Підготуйте дані про статус резидента й доходи за межами Канади.
• Якщо дохід невисокий, знайдіть волонтерську податкову клініку поблизу. Там допоможуть подати декларацію безкоштовно.

Judge: The facts match the source: the April 30 deadline, the July recalculation, both parents, forms RC66 and RC66SCH, the $8,157 maximum, and the volunteer tax clinics. The glossary names are used correctly, and the action list adds no invented specifics.
- The headline is natural and has one fact. It leaves out the April 30 deadline and the "even with no income" detail, which is the strongest hook.
- The "Що можна зробити" list repeats much of the body text almost word for word, so it is padded.
- The post ends on the list, not on what happens next, for example when payments resume after filing.
- Some wording is slightly stiff: "заново визначає суму", "оформили допомогу". "CRA My Account" is left in English, which is acceptable as a proper name.

### health-canada-recall-tips

**У Канаді дитяча суміш Maple Meadow може бути заражена бактерією**

Міністерство охорони здоров'я Канади (Health Canada) попередило батьків, що в трьох партіях сухої дитячої суміші Maple Meadow може бути бактерія Cronobacter. Годувати малюків цією сумішшю більше не радять.

Йдеться про банки по 800 грамів. Їх продавали в продуктових магазинах і аптеках по всій Канаді. На банках указано, що суміш найкраще спожити до червня 2027 року, а код партії надрукований на денці. Про випадки захворювання поки не повідомляли.

Інфекція Cronobacter трапляється рідко, але новонароджені можуть перенести її тяжко. Найбільше ризикують недоношені діти й малюки зі слабким імунітетом. У хворої дитини може бути гарячка, поганий апетит, незвичний плач і сильна млявість.

Суміш із цих партій треба повернути в магазин, де ви її купили, — там вам віддадуть гроші. Якщо після суміші в дитини з'явилися симптоми, негайно зверніться до лікаря або зателефонуйте за номером 811.

Що можна зробити:
• Якщо вдома є банка Maple Meadow на 800 г, гляньте на денце. Порівняйте код партії з кодами у повідомленні міністерства про відкликання.
• Відкладіть банку з відкликаної партії окремо, щоб її випадково не відкрили. Потім занесіть її в магазин, де купували, і заберіть гроші.
• Якщо дитина захворіє, скажіть лікареві або на лінії 811, що вона пила суміш Maple Meadow, і назвіть код партії.
• Перш ніж обрати для дитини іншу суміш, порадьтеся з лікарем або фармацевтом.

Judge: Accuracy: mostly faithful. Minor slips: "Годувати більше не радять" softens the source's firm "should not feed / stop using". "Там вам віддадуть гроші" is OK. The action list adds "compare the code with the codes in the ministry's recall notice", but the source doesn't mention such a notice or that the lot codes are listed anywhere. The source gives no specific lot codes, so this is an unsupported detail. "Назвіть код партії" to the doctor is an invented extra, though harmless. "Ризикують недоношені діти" is fine. Language: natural overall, but "Йдеться про", "на денці" and "перенести її тяжко" are slightly stiff. The English name in brackets is required by the glossary, which is fine. "Сухої дитячої суміші" is fine. Headline: "може бути заражена бактерією" is vague, because it doesn't name the bacteria or say it's a recall. It doesn't say who acted (Health Canada) or that three lots were pulled. It's also a bit bland and doesn't tell parents to stop using it. Story: the lede is a flat retelling. It doesn't open with the action (stop feeding, return the formula). The order follows the source, and the action list repeats the body: return to the store, call 811 and the symptoms. It ends on advice to consult a doctor about another formula, which is generic. It never says what comes next (for example, whether more updates are coming). It's a correct retelling but not a strong story.

### region-quebec-story

**Суд дозволив Квебеку й далі обмежувати кількість нових місць у дитсадках**

Квебек і надалі видаватиме не більше 2000 нових дозволів для субсидованих дитсадків на рік. Апеляційний суд провінції визнав, що таке правило законне. Рішення оприлюднили в четвер, його одностайно підтримали всі троє суддів.

Правило оскаржувала коаліція батьківських організацій. Вона вважає, що ліміт несправедливий щодо новоприбулих сімей, бо вони частіше за інших стоять у черзі на місце в дитсадку.

Суд натомість зазначив, що провінція має право сама планувати, як розширювати мережу дитсадків.

Черга тим часом велика. За даними міністерства у справах сім'ї Квебеку, на місце чекають близько 33 000 дітей.

Адвокат коаліції Марк-Андре Тремблей розповів, що його клієнти думають, чи оскаржувати рішення у Верховному суді Канади. На це в них є 60 днів.

Failed checks: people: no original name in brackets: Marc-André Tremblay

Judge: Accuracy: the post is mostly faithful. "Тремблей" is a fine rendering of Tremblay. "Ліміт... надалі видаватиме не більше 2000" is a slight extension, since the source says the rule caps permits at 2,000 a year. The source also says "considering an appeal within the 60-day deadline", and "на це в них є 60 днів" is acceptable. The claim that newcomers "стоять у черзі частіше за інших" matches the source ("more likely to be on waiting lists"). Minor: "підтримали одностайно всі троє суддів" is fine (3-0). Language: mostly natural. "Дитсадки" is colloquial and fine, but the source says "daycare", which are childcare centres (services de garde), not kindergartens, so "дитсадки" is a slight shift. "Місць у дитсадках" in the headline conflates permits with places: the cap is on permits, not places. That is a small distortion. "Черга тим часом велика" is a little filler-like. Headline: natural, one fact, no name. But "місць" vs "дозволів" is imprecise. Usefulness/story: the lede is a ruling summary, not a strong human angle. There is no clear explanation of why it matters to Ukrainian newcomers, though the newcomer angle is mentioned. The ending, on a possible Supreme Court appeal, is good and forward-looking. The 33,000 waiting-list figure is placed after the court's reasoning and reads slightly disconnected. The glossary term is used correctly, once, inside the sentence.

### whole-story

**Близько 300 українців у Вінніпезі втратять вечірні курси англійської**

Як вивчати англійську, якщо цілий день на роботі, а вдома діти? Таке питання постало перед сотнями новоприбулих у Вінніпезі. Організація Prairie Welcome Centre, яка допомагає їм облаштуватися, 31 березня закриває вечірні курси англійської.

Причина в тому, що змінився порядок розподілу федеральних грошей на допомогу новоприбулим. Через це грант організації цього року скоротили на 18%, розповіла її директорка Лена Гарт (Lena Hart).

Торік Prairie Welcome Centre допомагав близько 2400 новоприбулим. Приблизно 1100 із них приїхали з України за програмою CUAET, і близько 300 українців ходять саме на вечірні заняття.

Вечірні курси обирали переважно ті, хто працює вдень. Гарт каже, що найбільше постраждають саме вони:

«Це люди, які мають дві роботи й дітей удома. Саме їх ми й втратимо».

Денні курси та семінари з пошуку роботи тривають, як і раніше. Студенти вечірніх груп можуть перейти на онлайн-курс, який проводить провінція. Він починається 7 квітня, а реєстрація відкривається 3 березня. Ще один варіант — записатися до списку очікування на денні курси.

Judge: Accuracy: the facts, numbers and dates match the source. One small slip: "перед сотнями новоприбулих" isn't in the source. It gives only about 300 Ukrainians in evening classes, not a total for all newcomers. Language: mostly natural. The bracketed "(Lena Hart)" is unnecessary. "Саме їх ми й втратимо" is a bit stiff for a quote. Headline: natural, with one fact, and no private name. "Втратять" slightly overstates things, because students can move to online or daytime classes. Story: the rhetorical-question lede is weaker than leading with the concrete change (classes end March 31, 300 Ukrainians affected). The ending, with the options and dates, is good. The quote is well placed. The post doesn't say that registration for the waiting list or daytime classes has no date in the source.

### headline-key-idea

**Фермерка відмовилася від 2000 доларів за доступ залізничної компанії до її землі**

Фермерка Рут Кімбол, яка господарює біля Маркдейла, відмовляється від 2000 доларів, які компанія Northline пропонує за доступ до її землі. «Мені не потрібні ваші 2000 доларів. Ця ферма в моїй родині вже 110 років», — каже вона. Дозвіл вона не підписала.

Такі листи надходять власникам ділянок в окрузі Грей. Northline — федеральна компанія, яку створили, щоб спланувати й збудувати пасажирську залізницю Оуен-Саунд — Торонто. Вона просить пустити на землю геодезистів, бо польові дослідження потрібні для вибору маршруту.

Проти проєкту виступає група мешканців Stop the Northline Route. Вона стверджує, що деяким власникам пропонували до 8000 доларів. У Northline кажуть, що власники можуть відмовитися, а без письмової згоди досліджень не проводитимуть.

Що можна зробити:
• Не підписуйте дозвіл одразу. Спершу уважно прочитайте, що саме ви дозволяєте.
• Якщо є питання, зателефонуйте до земельного офісу Northline. Запишіть дату розмови й те, що вам відповіли.
• Перед підписанням можна порадитися з юристом, який працює із земельними питаннями.
• Зберігайте лист і копії всіх документів, які підписуєте.

Failed checks: people: no original name in brackets: Ruth Kimball

Judge: Accuracy: the headline says she "refused" the money. The source only says she said she doesn't want it and has not signed, so this is slightly stronger than the source. The post doesn't say these letters are a "new round". Otherwise the facts match: 2,000 and 8,000 dollars, 110 years, Markdale, the group's claim, and Northline's statement.

Language: mostly natural. "земельний офіс" is a slight calque of "land office". "доступ залізничної компанії до її землі" is a stiff noun chain. The group's English name is left untranslated without explanation, which is acceptable.

Headline: it has one fact and no private name, as the editors require. It is wordy and a bit bureaucratic. It doesn't mention Grey County or the rail line, so it is less concrete than it could be.

Story: it opens with a person and a quote, and the order is clear. It ends with a generic advice list instead of what happens next. The source gives no next step beyond calling the land office. The advice is safe and general, and it invents no specifics. The advice to consult a lawyer and keep copies is reasonable.

