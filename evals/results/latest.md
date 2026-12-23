# Evaluation results

2026-12-23 · model `claude-sonnet-5-5` · prompts `c3dcfdfb` · 5/5 posts written · 0/0 bad sources held back · **0/5 passed every check** · 57 Claude calls · $0.93 ($0.187 per post)

| Check | Pass rate |
| --- | --- |
| facts | 80% |
| glossary | 100% |
| people | 100% |
| names_kept | 100% |
| language | 100% |
| form | 100% |
| reviewer | 80% |
| grounded | 80% |

| Judge (1-5) | Average |
| --- | --- |
| accuracy | 3.80 |
| language | 4.00 |
| usefulness | 3.20 |
| headline | 3.60 |
| story | 3.00 |

## Cases

| Case | facts | glossary | people | names_kept | language | form | reviewer | grounded | Judge (acc/lang/use) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| rcmp-deepfake | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | 3/4/4 |
| statcan-population | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| akwesasne-policing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| quebec-museum | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |
| whole-story | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 4/4/3 |

## Details

### rcmp-deepfake

**Любовні шахраї виманили в жителів Метро-Ванкувера 2,3 мільйона доларів**

Канадська королівська кінна поліція (RCMP) попереджає мешканців Метро-Ванкувера про любовних шахраїв. Вони видають себе за реальних людей за допомогою відео, яке створює штучний інтелект.

Цього року про втрату грошей повідомили 85 людей у регіоні. Разом вони віддали шахраям 2,3 млн доларів.

Здебільшого шахрай знайомився з жертвою в застосунку для побачень або в соцмережах. Потім вони спілкувалися в коротких відеодзвінках. Вигадана особа здавалася справжньою завдяки дипфейку — підробленим обличчю і голосу.

Пріа Сандгу з відділу фінансових злочинів RCMP у Саррі каже, що такі дзвінки виглядають справжніми, тому ці шахрайства й спрацьовують так добре. За словами Сандгу, шахрай спершу здобуває довіру, а потім просить гроші. Причини він називає різні: термінове лікування, заблокований банківський рахунок або вигідне вкладення.

Поліція радить насторожитися, якщо:
▪️ співрозмовник не може зустрітися наживо;
▪️ дзвінок раптом обривається, коли ви просите повернути голову;
▪️ людина просить надіслати криптовалюту або подарункові картки.

Якщо ви вже переказали гроші, негайно зв'яжіться з банком. Також повідомте місцеву поліцію та Канадський антишахрайський центр.

Failed checks: reviewer: Немає в джерелі: RCMP stands for Royal Canadian Mounted Police (Канадська королівська кінна поліція).; grounded: 1 of 16 facts not found in the source

Judge: Accuracy: "Priya Sandhu" is rendered "Пріа Сандгу" — the name is transliterated in an odd way (should be Прія Сандгу/Сандху); the rank "Sgt." (сержант) is dropped. "Виманили" in the headline implies all 2.3M was taken by deception, which is OK, but "so far this year" is turned into "цього року" fine. "Термінове лікування" for "medical emergency" is a slight narrowing. "Вигідне вкладення" is a mild distortion of "investment opportunity". Source says "most cases"; post says "здебільшого шахрай..." fine. Language: mostly natural, but the quote is paraphrased, which is acceptable; "вигадана особа" and "вигідне вкладення" are slightly stiff. Headline: one fact and natural, but it omits the warning/deepfake angle and the "виманили" framing says nothing on AI; "любовні шахраї" is a bit odd, and it doesn't say 85 people. Story: the lede is a standard retelling, with the police warning first and the number second; the quote that carries the story is turned into indirect speech; the ending with advice is useful but no what's-next. Glossary name used correctly once in the sentence.

### statcan-population

**Населення Канади за третій квартал зросло лише на 0,2 %**

Для третього кварталу це найповільніше зростання з 2020 року, повідомило Статистичне управління Канади (Statistics Canada). Станом на 1 жовтня в країні жили 41,7 млн людей.

Населення зросло майже винятково завдяки тим, хто отримав постійне резидентство (PR). А от тимчасових резидентів стало на 65 тисяч менше. Це, зокрема, іноземні студенти й тимчасові іноземні працівники.

Так сталося після того, як федеральний уряд за останні два роки обмежив кількість дозволів на навчання і змінив правила програм тимчасової праці. Оттава хоче, щоб частка тимчасових резидентів серед населення була меншою.

Економісти кажуть, що через повільніше зростання населення оренда у великих містах може дорожчати не так стрімко. Водночас у медицині та будівництві може стати ще складніше знайти працівників.

Серед провінцій найшвидше зросло населення Альберти — на 0,5 %. В Онтаріо та Британській Колумбії воно збільшилося менш ніж на 0,1 %.

Judge: Accuracy: mostly faithful. "Новоприбулі/ті, хто отримав постійне резидентство" is a slight reinterpretation of "new permanent residents" (source says growth came from new permanent residents, not those who got status inside Canada). "Оттава" is used for the federal government, fine. "Зокрема" for "which includes" is OK. Rent "may rise less sharply" is a small softening of "ease pressure on rents". Language: fairly natural; "(PR)" and "(Statistics Canada)" follow the glossary, but "PR" is used where the glossary asks for "постійне резидентство (PR)", which is correct. "Оттава" is the less standard spelling (Оттава is acceptable, but "Оттава" is the common form). "Так сталося після того, як" is slightly stiff/translated. Usefulness: states the facts but never explains what this means for Ukrainians in Canada (students, workers, renters, those seeking PR); no forward look or "what's next". Headline: one clear fact, natural, but dry, with no human angle, and "лише" adds a slight editorial tone not in the source. Story: correct retelling in source order, with a flat lede and no quote or next step. It ends on a provincial detail, not on what comes next. Province detail is placed last and reads as a list.

### akwesasne-policing

**Провінційна поліція Онтаріо патрулюватиме річку й дороги разом із поліцейськими-могавками**

Рада могавків Аквесасне та Провінційна поліція Онтаріо (OPP) підписали п'ятирічну угоду на 12 млн доларів. Про це в понеділок повідомила рада.

Тепер поліція Аквесасне й OPP спільно патрулюватимуть річку та дороги поблизу громади. Сама громада лежить на межі Онтаріо, Квебеку та штату Нью-Йорк.

За ці гроші також облаштують новий відділок поліції на острові Корнуолл і навчать вісьмох нових поліцейських.

Велика вождиня Лора Бенедикт пояснила, що на виклики в громаді першими приїжджають саме поліцейські-могавки, і угода це враховує. За її словами, вони знають ці води й місцеві родини, а тепер матимуть і ресурси для своєї роботи.

В OPP повідомили, що спільні патрулі насамперед боротимуться з контрабандою та дбатимуть про безпеку на воді влітку.

Judge: Accuracy: the post turns "highways" into "дороги", which is acceptable. "Mohawk Council of Akwesasne" is rendered as "Рада могавків Аквесасне", which is fine. The headline says OPP will patrol "разом із поліцейськими-могавками", which is faithful. Small slips: "Велика вождиня" is the usual rendering of Grand Chief, but "Лора Бенедикт" has no title in the lede. "Тепер ... патрулюватимуть" implies the patrols have already started, while the source says only that the deal has been signed. The quote is paraphrased, so the strongest line, "Our officers know these waters and these families", is lost as a direct quote. The OPP's smuggling focus is correctly stated, but "насамперед боротимуться" is slightly stronger than "focus on".
Language: mostly natural. "Облаштують відділок" is acceptable. "Дбатимуть про безпеку на воді" is a little stiff. "Навчать вісьмох нових поліцейських" is fine. The phrase "на виклики ... першими приїжджають" is a free rendering of "first responders" and is natural.
Usefulness: the post says what was agreed, but it gives no reason this matters to Ukrainians in Canada. It also gives no next step, such as when the station will be built or when the patrols start. The source doesn't say, so that omission is honest.
Headline: it is clear and has one fact, but it leaves out the $12 million and the Akwesasne community. "Патрулюватиме річку й дороги" is a bit vague, and it doesn't say where.
Story: the lede is the agreement, with no number or person up front. The order is correct. It ends with the OPP's focus rather than with what happens next. The quote that carries the story is paraphrased. It is a correct retelling, not a strong newsroom piece.

### quebec-museum

**Музей сучасного мистецтва Монреаля відкриється після ремонту виставкою художниці з Харкова**

Музей сучасного мистецтва Монреаля знову прийматиме відвідувачів із суботи. Будівлю на Place des Arts реконструювали чотири роки, а ремонт коштував 40 млн доларів. Першу виставку присвятили художниці з Харкова Катерині Лисенко, яка живе в Монреалі з 1998 року.

Після ремонту галереї музею стали більшими на 2000 квадратних метрів. З боку вулиці Сент-Катрін з'явився новий вхід. Крім того, музей облаштував терасу, на яку можна зайти безкоштовно.

Безкоштовним буде й вхід до самого музею, але лише в першу неділю кожного місяця.

На виставці покажуть 60 робіт Лисенко з різних років. Серед них — серія великих полотен, які художниця написала після поїздки до рідного міста у 2023 році.

На попередньому показі в четвер Лисенко сказала: «Я хотіла, щоб люди побачили Харків як місто світла, студентів і музики, а не лише як місце з новин».

Виставка триватиме до 12 квітня.

Judge: Accuracy: facts match. Minor: "галереї стали більшими на 2000 м²" slightly distorts "added 2,000 sq m of gallery space". "Першу виставку присвятили" and "з різних років" ("з різних років" is not in the source, a small invention). "Музей знову прийматиме відвідувачів із суботи" is fine. The date of the opening Saturday is not given, which the source also omits.
Language: mostly natural. "Облаштував терасу" is OK. "На попередньому показі" is a bit stiff. "Place des Arts" is left in Latin script, and "Сент-Катрін" is acceptable. "Лисенко сказала" is fine. The post is a bit choppy, with a one-sentence paragraph on free entry.
Usefulness: the post is clear, but it doesn't say why it matters to Ukrainians in Canada beyond the Kharkiv link. It doesn't highlight the free Sunday or the Kharkiv theme as practical info. The "Крім того" connector is filler.
Headline: one natural sentence with one fact, but it is long and combines the reopening and the exhibition. The name is not in the headline, which complies with the rules. Fine overall.
Story: the lede is a generic reopening, not the strongest angle for this audience (a Kharkiv-born artist's exhibition). The quote sits near the end, and the post ends with the exhibition's closing date, which is acceptable. It is a correct retelling but not a reframed story.

### whole-story

**Близько 300 українців у Вінніпезі втратять вечірні курси англійської**

З 31 березня агенція Prairie Welcome Centre у Вінніпезі закриває вечірні курси англійської. Серед студентів, які на них навчаються, близько 300 українців, що приїхали до Канади за програмою CUAET.

Директорка агенції Лена Гарт каже, що цього року їм скоротили грант на 18 %, бо федеральні кошти на підтримку новоприбулих тепер розподіляють інакше. Торік агенція допомогла близько 2400 людям.

Увечері вчилися здебільшого ті, хто вдень працює.

«Це студенти, які мають дві роботи й дітей удома. Саме їх ми й втратимо», — сказала Гарт.

Денні курси та семінари з пошуку роботи триватимуть і далі. Студенти вечірніх груп можуть перейти на онлайн-курс, який проводить провінція. Він почнеться 7 квітня, а зареєструватися можна буде з 3 березня. Є й інший варіант — записатися в чергу на денні заняття.

Що поки невідомо:
▪️ Чи досить швидко рухатиметься черга на денні курси для тих, хто не може вчитися в робочий час?
▪️ Скільки українців обере онлайн-курс, а скільки стане в чергу на денні заняття?
▪️ Чи відновлять агенції грант і чи повернуться вечірні курси?

Failed checks: facts: missing: 1 ?100

Judge: Accuracy: the facts match the source (18%, 2,400, 300, 31 March, 7 April, 3 March). Small stretch: "бо федеральні кошти тепер розподіляють інакше" states a direct cause that the source only implies. "Втратять" slightly overstates, since students can move online or join a waitlist. The 1,100 CUAET figure is left out, so the 300 lacks context.
Language: mostly natural. "Серед студентів, які на них навчаються, близько 300 українців, що приїхали…" is clumsy and translated. The one-line paragraph "Увечері вчилися здебільшого…" is abrupt. "Агенція допомогла 2400 людям" is a bit bureaucratic.
Usefulness: the post gives the options and dates, but they are buried mid-text. The closing "Що поки невідомо" list is speculation and padding. None of those questions come from the source, and the third is not supported by it. The post has no practical advice, such as who to contact or what to do before 3 March.
Headline: natural, one fact, no private name, and it is about people. It does not mention that alternatives exist.
Story: the lede is decent and the quote carries the story. The ending is a list of open questions, not what happens next (registration and class dates). The order could be better: the options for affected students should come before the speculation.

