#!/usr/bin/env python3
# Build Russian version of brain-selector page
import html, re, sys
from pathlib import Path

SRC = Path("/Users/andrew/Projects/brain-selector/index.html")
DST = Path("/Users/andrew/Projects/brain-selector/ru.html")

T = {
# ---------- Structured ----------
"SCAMPER Method": ("Метод SCAMPER", "Прогони идею через семь линз: заменить, комбинировать, адаптировать, модифицировать, найти другое применение, убрать, перевернуть"),
"Six Thinking Hats": ("Шесть шляп мышления", "Разбери проблему шестью способами по очереди: факты, чувства, выгоды, риски, новые идеи, процесс"),
"Lotus Blossom": ("Цветок лотоса", "Тема в центре сетки 3×3, заполни восемь клеток вокруг, затем сделай каждую из них центром собственной сетки 3×3"),
"Worst Possible Idea": ("Худшая возможная идея", "Придумай самые ужасные решения, какие можешь, затем переверни каждое в урок, как сделать правильно"),
"Disney Method": ("Метод Диснея", "Проведи идею через три комнаты: Мечтатель (всё можно), Реалист (как мы это построим), Критик (что сломается)"),
"Starbursting": ("Звёздный штурм (Starbursting)", "Допрашивай идею только вопросами — кто, что, где, когда, почему, как — вычерпай каждый, прежде чем отвечать"),
"Mind Mapping": ("Интеллект-карта", "Ветви от центральной темы, каждый узел порождает потомков; иди по касательным, пусть паутина разрастается"),
"Crazy 8s": ("Crazy 8s: восемь идей за восемь минут", "Восемь идей за восемь минут, по одной в клетку, без правок — скорость обгоняет внутреннего критика"),
"How Might We": ("Как бы нам… (How Might We)", "Переформулируй проблему в пачку вопросов «Как бы нам…», затем штурмуй самый острый из них"),
"Job to Be Done": ("Работа, которую нужно сделать (JTBD)", "Спроси, какую работу пользователь на самом деле нанимает продукт выполнять, и генерируй идеи вокруг неё, а не вокруг придуманной фичи"),
"Empathy Map": ("Карта эмпатии", "Опиши, что пользователь говорит, думает, делает и чувствует в связи с проблемой, затем вычерпай из каждого квадранта неудовлетворённую потребность"),
"Backcasting": ("Бэккастинг: из будущего назад", "Зафиксируй готовое будущее в ярких деталях, затем иди назад шаг за шагом к единственному первому действию"),
"Decision Tree Mapping": ("Дерево решений", "Нарисуй все точки выбора и ветви, которые из них расходятся, проследи каждую до результата и риска"),
"Solution Matrix": ("Матрица решений", "Сопоставь переменные проблемы с подходами к решению, оцени каждую клетку, ищи лучшие пары и пустые пробелы"),
"Trait Transfer": ("Перенос черт", "Назови, что делает успешным нечто из другой области, и привей эти выигрышные черты своей задаче"),
# ---------- Deep ----------
"Five Whys": ("Пять «почему?»", "Спрашивай «почему?» пять раз цепочкой: каждый ответ ведёт к следующему, пока не дойдёшь до корневой причины под симптомом"),
"Provocation Technique": ("Провокационная техника", "Скажи заведомо абсурдное утверждение и разработай его: «как это может быть полезно?» Извлеки спрятанный внутри рабочий принцип"),
"Assumption Reversal": ("Переворот допущений", "Выпиши все допущения, вшитые в проблему, переверни каждое в противоположность и построй решение на перевёрнутом фундаменте"),
"Question Storming": ("Штурм вопросами", "Генерируй только вопросы о проблеме, ответы запрещены, пока не прояснится настоящая проблема, которую стоит решать"),
"Causal Loop Mapping": ("Карта причинных петель", "Схематизируй петли обратной связи между причинами и следствиями, найди усиливающие и балансирующие циклы и ударь в точку рычага"),
"Morphological Analysis": ("Морфологический анализ", "Выдели независимые параметры проблемы, сгенерируй варианты для каждого и комбинируй их, чтобы найти непробованные конфигурации"),
"Laddering": ("Лестница (ладдеринг)", "Спрашивай «а что это тебе даст?» по цепочке, пока не дойдёшь до реальной потребности в основе, и генерируй идеи уже на этом уровне"),
"TRIZ Contradiction": ("Противоречие ТРИЗ", "Назови ключевое противоречие (что улучшается, только если другое ухудшается), затем ищи способы выиграть в обоих, а не обменять одно на другое"),
"Fishbone Diagram": ("Диаграмма Исикавы (рыбья кость)", "Разбей позвоночник проблемы на категории причин (люди, процесс, инструменты, среда) и вычерпай каждую кость на вклад в причину"),
"Build on What Works": ("Опора на то, что работает", "Назови, что уже получается и почему, и генерируй идеи, как это усилить и расширить, а не чинить сломанное"),
"Constraint Mapping": ("Карта ограничений", "Выпиши все ограничения, раздели реальные и воображаемые, затем атакуй каждое: раствори, обойди или преврати в актив"),
"Failure Analysis": ("Анализ провала", "Разбери релевантный провал: что сломалось, почему, какой урок остался и как применить эту мудрость здесь"),
"Emergent Thinking": ("Эмерджентное мышление", "Перестань продавливать решение; наблюдай, какие паттерны система воспроизводит сама, и назови то, что пытается прорасти"),
# ---------- Creative ----------
"What If Scenarios": ("Сценарии «что если»", "Подрывай по одному ограничению за раз — безлимитный бюджет, всё наоборот, проблема исчезла — и лови, что врывается на освободившееся место"),
"Analogical Thinking": ("Аналогическое мышление", "Спроси «на что это похоже?» и укради паттерн решения из области, которая ответит"),
"First Principles Thinking": ("Мышление от первых принципов", "Разложи каждое допущение до базовых фактов и собери решение с нуля на одной правде"),
"Forced Relationships": ("Принудительные связи", "Возьми два случайных несвязанных объекта и строй мост между ними, пока не выпадет идея"),
"Time Shifting": ("Сдвиг во времени", "Реши задачу как ремесленник 1900-х, затем как колонист 2150-го — собери ограничения и приёмы эпох"),
"Metaphor Mapping": ("Метафорическое картирование", "Объяви, что проблема ЕСТЬ выбранная метафора, разверни метафору целиком и сопоставь каждую часть обратно — найди инсайты"),
"Cross-Pollination": ("Перекрёстное опыление", "Спроси, как разрулила бы совсем другая индустрия — казино, скорая, пасечники — и адаптируй их ход"),
"Concept Blending": ("Смешение концепций", "Сплавь два понятия в одну новую гибридную категорию и назови, чем становится слияние, а не просто сумма"),
"Reverse Brainstorming": ("Обратный мозговой штурм", "Генерируй не решения, а проблемы: «как сделать, чтобы это провалилось?» — затем выверни каждую в обратное"),
"Sensory Exploration": ("Сенсорное исследование", "Допроси идею каждым чувством — её вкус, запах, звук, фактуру — чтобы вытащить неаналитические углы"),
# ---------- Biomimetic ----------
"Nature's Solutions": ("Решения природы", "Назови организм, который уже решил твою задачу, и скопируй его механизм в свой дизайн"),
"Ecosystem Thinking": ("Экосистемное мышление", "Опиши задачу как экосистему: кто кого ест, кто партнёр, что разлагается, что заполняет пустоты"),
"Evolutionary Pressure": ("Эволюционное давление", "Породи много уродливых вариантов, примени жёсткое правило отбора, скрещивай выживших и повторяй, пока не адаптируется"),
"Predator & Prey": ("Хищник и жертва", "Выбери угрозу своей идее и спроектируй защиту, камуфляж или побег, которые выработало бы животное"),
"Metamorphosis Stages": ("Стадии метаморфоза", "Прогони идею через яйцо, личинку, куколку и имаго: радикально другая форма и назначение на каждой стадии"),
"Swarm Logic": ("Логика роя", "Запрети мастер-план: реши задачу простыми локальными правилами, которые соблюдает каждый агент, чтобы порядок возник снизу"),
# ---------- Cultural ----------
"Indigenous Wisdom": ("Мудрость коренных народов", "Спроси, как подошла бы к этому традиционная система знаний — назови культуру и войди в её вековой способ решать проблемы"),
"Fusion Cuisine": ("Фьюжн-кухня", "Выбери две несвязанные культуры и принудительно смешай их подходы; собери гибрид, который ни одна по отдельности не изобрела бы"),
"Ritual Innovation": ("Инновация как ритуал", "Перепроектируй идею как церемонию — определи порог, жесты и трансформацию, которую проходят участники"),
"Mythic Frameworks": ("Мифические рамки", "Наложи задачу на миф: назови архетипы, найди параллельный сюжет и позволь его структуре диктовать развязку"),
"Proverb Mining": ("Добыча пословиц", "Собери пословицы разных культур на эту тему и построй решение из той, что сильнее всего спорит с твоими допущениями"),
"Ancestor Council": ("Совет предков", "Созови трёх предков или старейшин из разных традиций, озвучь вердикт каждого по твоей идее и примирь разногласия"),
"Trickster's Gambit": ("Гамбит трикстера", "Войди в образ трикстера — койота, Ананси, Локи — и реши задачу, схитрив, перевернув или нарушив священное правило"),
# ---------- Speculative Future ----------
"Scenario Cross": ("Пересечение сценариев", "Выбери две высоковлияющие неопределённости, скрести их в четыре будущего и найди ход, который выигрывает в каждом"),
"Time Horizon Ladder": ("Лестница горизонтов", "Реши идею на 1 год вперёд, потом на 10, потом на 100 — отметь, что выживает, ломается или становится абсурдом на каждой ступени"),
"Post-Scarcity Test": ("Тест на пост-дефицит", "Допусти, что ключевое ограничение (деньги, энергия, время, внимание) теперь бесконечно и бесплатно — чем становится идея?"),
"Utopia vs Dystopia Split-Screen": ("Утопия против антиутопии", "Напиши одно и то же будущее дважды: брошюру, где всё вышло идеально, и заголовок, где всё пошло ужасно"),
"Sci-Fi Artifact From the Future": ("Артефакт из будущего", "Опиши один физический предмет, рекламу или новостной клип из мира, где эта идея уже победила, и восстанови идею по артефакту"),
"Emerging Tech Collision": ("Столкновение с новыми технологиями", "Принудительно пожени идею с фронтирной технологией (AGI, термояд, нейроимпланты, редактирование генов) и спроси, что родится"),
"What-If-The-World-Changed Card Flip": ("Мир изменился (карта-перевёртыш)", "Вытяни дикий сдвиг мира (нет приватности, население вдвое меньше, жизнь 200 лет) и перепроектируй идею под этот мир"),
"Future Anthropologist Dig": ("Раскопки антрополога будущего", "Учёный 2200 года откапывает твою идею как реликвию — что он заключает о нас и чем это заменили?"),
# ---------- Quantum ----------
"Observer Effect": ("Эффект наблюдателя", "Спроси, как сам акт наблюдения, измерения или запуска этой идеи меняет то, что ты пытаешься ухватить"),
"Entanglement Thinking": ("Квантовая запутанность", "Свяжи две далёкие части проблемы и потребуй, чтобы изменение в одной мгновенно переворачивало другую — вскрой скрытую связь"),
"Superposition Collapse": ("Схлопывание суперпозиции", "Держи все конкурирующие решения живыми одновременно, затем назови единственное ограничение, которое схлопывает их в одного победителя"),
"Relativity Frame Shift": ("Смена системы отсчёта", "Прогони идею из радикально другой оптики — медленный пользователь, конкурент, ты-из-будущего — и посмотри, что исказится"),
"Field Lines": ("Силовые линии", "Считай цель зарядом и нарисуй невидимые силы, тянущие каждого стейкхолдера к ней или от неё"),
"Quantum Tunneling": ("Квантовое туннелирование", "Допусти, что идея может пройти сквозь «невозможный» барьер, а не обойти его — что на той стороне и как добраться туда дёшево"),
# ---------- Wild ----------
"Chaos Engineering": ("Инженерия хаоса", "Намеренно ломай идею всеми способами, которыми она может провалиться, и пересобери только то, что выжило в обломках"),
"Guerrilla Gardening Ideas": ("Партизанское садоводство", "Посади решение в самое неожиданное место и дай ему расти подпольно, пока оно всех не удивит"),
"Pirate Code Brainstorm": ("Пиратский кодекс", "Кради лучшее отовсюду, ремиксуй без разрешения, бери что работает и беги"),
"Zombie Apocalypse Planning": ("План на зомби-апокалипсис", "Общество рухнуло — оставь от идеи только то, что выживет без энергии, правил и поддержки"),
"Drunk History Retelling": ("Пьяная история", "Объясни так, будто выпил три кружки: без фильтра и жаргона, только сырая до глупости простая правда"),
"Anti-Solution": ("Анти-решение", "Придумай, как сделать проблему катастрофически хуже, затем переверни каждый саботаж в исправление"),
"Elemental Forces": ("Стихии", "Пусть огонь, вода, земля и воздух лепят твою идею по-своему, а ты смотри, что уцелеет"),
# ---------- Absurdist ----------
"Villain's Monologue": ("Монолог злодея", "Расскажи о задаче как злодей, хвастающийся своим коварным планом; дьявольский план выдаёт настоящее решение"),
"Explain It to a Golden Retriever": ("Объясни золотистому ретриверу", "Перескажи идею возбуждённому псу, для которого важны только вкусняшки, мячик и сон; оставь то, что выживет"),
"Infomercial at 3AM": ("Телемагазин в три часа ночи", "Продай свою сырую идею как отчаянный ночной телемагазин: «Но подождите, это ещё не всё!» — пока не вывалятся фичи"),
"Drunk Uncle at Thanksgiving": ("Пьяный дядя за столом", "Пусть самый громкий и без фильтров родственник выскажется о проблеме; выкопай из безумных горячих тейков спрятанную правду"),
"Cursed Genie": ("Проклятый джинн", "Загадай желание и дай злобному джинну исполнить его максимально буквально и катастрофично; залатай каждую лазейку"),
"Three Rounds of Stupid": ("Три раунда глупости", "Раунд 1 — абсурдные идеи, раунд 2 — сделать каждую ещё абсурднее, раунд 3 — найти самое маленькое серьёзное зерно в самой глупой"),
# ---------- Theatrical ----------
"Time Travel Talk Show": ("Ток-шоу с машиной времени", "Проведи ток-шоу с интервью у себя из прошлого, настоящего и будущего и вытяни из каждой эпохи совет по задаче"),
"Alien Anthropologist": ("Инопланетный антрополог", "Стань озадаченным инопланетянином, изучающим проблему, и вслух расскажи, что в ней кажется странным, произвольным или безумным"),
"Dream Fusion Laboratory": ("Лаборатория слияния мечты", "Озвучь невозможное фантастическое решение первым, затем восстанови переходные шаги обратно к реальности"),
"Emotion Orchestra": ("Оркестр эмоций", "Проведи отдельный раунд от каждой эмоции (ярость, радость, страх, надежда), затем сведи их конфликтующие идеи в гармонию"),
"Parallel Universe Cafe": ("Кафе параллельных вселенных", "Перепиши один фундаментальный закон реальности (физику, экономику, соцнормы) и реши задачу в этих законах"),
"Persona Journey": ("Путь персоны", "Воплоти архетип и реши задачу в его образе, назвав то, что эта персона видит, а ты обычно — нет"),
"Devil's Advocate Courtroom": ("Суд адвоката дьявола", "Устрой процесс: обвиняй идею, защищай её, затем вынеси вердикт присяжных — каждую роль отыграй до конца"),
# ---------- Constraint ----------
"Kill the Crown Jewel": ("Убей главную драгоценность", "Удали единственную лучшую и самую любимую фичу — и перепроектируй всё, чтобы победить без неё"),
"1000x Budget": ("Бюджет ×1000", "Представь, что деньги, время и люди бесконечны — спроектируй абсурдную версию, затем выкопай идеи, которые реально можно украсть"),
"Ship in 60 Minutes": ("Релиз за 60 минут", "Ты запускаешься через час тем, что уже под рукой — назови, что режешь, подделываешь или одалживаешь"),
"The $0 Mandate": ("Мандат «0 рублей»", "Достигни цели, потратив буквально ноль — без инструментов, найма и рекламы; только люди, услуги за услугу и то, что уже есть"),
"One Feature Only": ("Только одна фича", "Можно оставить ровно одну возможность и ничего больше — выбери её и сделай единственную вещь невероятно хорошей"),
"Crank the Dial to 11": ("Крути ручку до 11", "Выбери одно измерение и доведи до нелепого предела — самый быстрый, большой, дешёвый, странный — и посмотри, что прорвётся"),
"Constraint Roulette": ("Рулетка ограничений", "Каждый раунд тяни жестокое случайное ограничение (без экранов, половина команды, один день) и решай заново; выжившие становятся реальными идеями"),
# ---------- Introspective Delight ----------
"Inner Child Conference": ("Конференция внутреннего ребёнка", "Отвечай как семилетний: наивные «почему-почему-почему», погоня за чудом, запрет на все скучные взрослые мысли"),
"Shadow Work Mining": ("Работа с тенью", "Назови, чего ты избегаешь, чему сопротивляешься или боишься в этом, затем копай там — там спрятан инсайт"),
"Values Archaeology": ("Археология ценностей", "Спрашивай «почему мне это важно?», пока не дойдёшь до незыблемой ценности, тайно управляющей выбором"),
"Future Self Interview": ("Интервью с будущим собой", "Возьми интервью у своего мудрого 80-летнего себя об этой задаче и запиши совет, который он даёт"),
"Body Wisdom Dialogue": ("Диалог с телесной мудростью", "Сканируй напряжение, дрожь или отклик в животе на каждый вариант; пусть телесное «да/нет» ведёт идеи"),
"Permission Giving": ("Выдача разрешения", "Напиши себе явное разрешение думать запретную, невозможную мысль — и подумай её вслух"),
"Secret Wish Confession": ("Признание тайного желания", "Прошепчи неловкое желание, которое ты здесь тайно хочешь, но не признаёшь, и построй идею, которая его чествует"),
"Mood Weather Report": ("Прогноз внутренней погоды", "Назови внутреннюю погоду прямо сейчас (туман, гроза, солнце) и генерируй идеи из этого точного эмоционального климата"),
# ---------- Collaborative ----------
"Yes And Building": ("Да, и… (Yes And)", "Никаких отрицаний: каждый начинает с «Да, и…» и добавляет к последней идее, наращивая цепочку принятых дополнений"),
"Brain Writing Round Robin": ("Письменный штурм по кругу", "Все молча пишут идеи, затем передают лист; ты достраиваешь то, что перед тобой оказалось, раунд за раундом"),
"Random Stimulation": ("Случайная стимуляция", "Вытяни случайное слово или картинку и принудительно свяжи с проблемой: «как ЭТО может подсказать решение?»"),
"Role Playing": ("Ролевая игра", "Каждый говорит от лица другого стейкхолдера: чего эта роль хочет, чего боится и что потребует от идеи"),
"Ideation Relay Race": ("Эстафета идей", "Тридцатисекундные ходы, без пауз: добавь одну идею, передай эстафету следующему, пока никто не успел передумать"),
"Idea Hot Potato": ("Горячая картошка", "Одна идея перекидывается по кругу; каждый поймавший должен мутировать её за 10 секунд и передать дальше, повторы запрещены"),
"Steal And Upgrade": ("Укради и улучши", "Возьми идею соседа, которой завидуешь, заяви на неё вслух и сделай заметно лучше, прежде чем вернуть"),
"Fold The Paper": ("Сложи бумагу", "Каждый добавляет одну строку к скрытому рисунку или фразе и видит только предыдущий фрагмент, потом разверните сюрреалистическое целое"),
}

CATS = {
    "Proven & Professional": "Проверенные и профессиональные",
    "Structured": "Структурные",
    "Deep": "Глубокие",
    "Creative": "Креативные",
    "Biomimetic": "Биомиметика",
    "Cultural": "Культурные",
    "Speculative Future": "Будущее",
    "Quantum": "Квантовые",
    "Wild": "Дикие",
    "Absurdist": "Абсурдные",
    "Theatrical": "Театральные",
    "Constraint": "Ограничения",
    "Introspective Delight": "Интроспектива",
    "Collaborative": "Коллаборативные",
}

GROUPS = {
    "Structured & Analytical": "Структурные и аналитические",
    "Creative & Generative": "Креативные и генеративные",
    "Wild & Playful": "Дикие и игровые",
    "Introspective & Personal": "Интроспективные и личные",
}

GOALS = {
    "novel": "Новая концепция",
    "unstuck": "Выйти из тупика",
    "planning": "Планирование",
    "feature": "Создать фичу",
    "strategy": "Стратегия",
    "diagnosis": "Диагностика",
    "personal": "Личное / жизнь",
}


def esc(s):
    return html.escape(s, quote=True)


def ru_label(chunk):
    # real technique card
    m = re.search(r'data-name="([^"]*)"\s+data-cat="([^"]*)"\s+data-desc="([^"]*)"\s+data-good="([^"]*)"', chunk)
    if m:
        name = html.unescape(m.group(1))
        cat = html.unescape(m.group(2))
        good = m.group(4).split("|")
        if name not in T:
            raise KeyError("missing translation: " + name)
        rn, rd = T[name]
        rc = CATS[cat]
        chunk = chunk.replace('data-name="%s"' % m.group(1), 'data-name="%s"' % esc(rn))
        chunk = chunk.replace('data-cat="%s"' % m.group(2), 'data-cat="%s"' % esc(rc))
        chunk = chunk.replace('data-desc="%s"' % m.group(3), 'data-desc="%s"' % esc(rd))
        chunk = re.sub(r'<span class="n">.*?</span>', '<span class="n">%s</span>' % esc(rn), chunk, count=1)
        chunk = re.sub(r'<span class="d">.*?</span>', '<span class="d">%s</span>' % esc(rd), chunk, count=1)
        gf = "Подходит для: " + " · ".join(GOALS[g] for g in good)
        chunk = re.sub(r'<span class="gf">.*?</span>', '<span class="gf">%s</span>' % esc(gf), chunk, count=1)
        return chunk
    # invent card
    m = re.search(r'data-invent="([^"]*)"', chunk)
    if m:
        cat = html.unescape(m.group(1))
        rc = CATS[cat]
        chunk = chunk.replace('data-invent="%s"' % m.group(1), 'data-invent="%s"' % esc(rc))
        chunk = re.sub(r'<span class="n">.*?</span>', '<span class="n">✨ Придумать технику в духе категории «%s»</span>' % esc(rc), chunk, count=1)
        chunk = re.sub(r'<span class="d">.*?</span>', '<span class="d">Придумай новую технику на ходу, в духе категории «%s»</span>' % esc(rc), chunk, count=1)
        return chunk
    raise ValueError("unrecognized label: " + chunk[:200])


def main():
    h = SRC.read_text(encoding="utf-8")

    # lang / title / theme label
    h = h.replace('<html lang="en">', '<html lang="ru">')
    h = h.replace('<title>BMad Method Brainstorming Selection</title>',
                  '<title>BMad Method · Выбор техники брейнсторминга</title>')
    h = h.replace('<meta name="description" content="Brainstorming technique selector: 108 techniques in 13 categories. Compose a session, copy the prompt, paste it into your AI chat.">',
                  '<meta name="description" content="Выбор техники брейнсторминга: 108 техник в 13 категориях. Соберите сессию, скопируйте промпт и вставьте в чат с AI.">')
    h = h.replace('<meta property="og:title" content="BMad Method Brainstorming Selection">',
                  '<meta property="og:title" content="BMad Method · Выбор техники брейнсторминга">')
    h = h.replace('<meta property="og:description" content="108 brainstorming techniques in 13 categories — pick techniques, copy the prompt, paste it into your chat.">',
                  '<meta property="og:description" content="108 техник брейнсторминга в 13 категориях — выберите техники, скопируйте промпт и вставьте в чат.">')
    h = h.replace('aria-label="Random: decrease"', 'aria-label="Случайно: уменьшить"')
    h = h.replace('aria-label="Random: increase"', 'aria-label="Случайно: увеличить"')
    h = h.replace('aria-label="Invent: decrease"', 'aria-label="Придумать: уменьшить"')
    h = h.replace('aria-label="Invent: increase"', 'aria-label="Придумать: увеличить"')
    h = h.replace('aria-label="AI picks: decrease"', 'aria-label="Выбор AI: уменьшить"')
    h = h.replace('aria-label="AI picks: increase"', 'aria-label="Выбор AI: увеличить"')
    h = h.replace('aria-label="Facilitation mode"', 'aria-label="Режим ведения"')
    h = h.replace('aria-label="Great for"', 'aria-label="Подходит для"')
    h = h.replace('aria-label="Toggle dark mode" title="Toggle dark mode"',
                  'aria-label="Переключить тёмную тему" title="Переключить тёмную тему"')

    # header text
    h = h.replace('<h1>BMad Method Brainstorming Selection</h1>',
                  '<h1>BMad Method · Выбор техники брейнсторминга</h1>')
    h = re.sub(r'<p class="sub">.*?</p>',
               '<p class="sub">Соберите сессию, нажмите <strong>«Скопировать промпт»</strong> и вставьте его обратно в чат, чтобы начать. 108 техник в 13 категориях. · <a href="index.html" style="color:var(--accent-ink)">English version</a></p>',
               h, count=1, flags=re.S)
    h = h.replace('<span class="glabel">Facilitation</span>', '<span class="glabel">Формат</span>')
    h = h.replace('data-mode="Facilitator" aria-pressed="true">Facilitator</button>', 'data-mode="Facilitator" aria-pressed="true">Фасилитатор</button>')
    h = h.replace('data-mode="Creative Partner" aria-pressed="false">Creative Partner</button>', 'data-mode="Creative Partner" aria-pressed="false">Креативный партнёр</button>')
    h = h.replace('data-mode="Ideate for me" aria-pressed="false">Ideate for me</button>', 'data-mode="Ideate for me" aria-pressed="false">Придумай за меня</button>')
    h = h.replace('<span class="glabel">Techniques</span>', '<span class="glabel">Техники</span>')
    h = h.replace('<span class="pill">Picked <b id="pickN">0</b></span>', '<span class="pill">Выбрано <b id="pickN">0</b></span>')
    h = h.replace('<span class="step">Random ', '<span class="step">Случайно ')
    h = h.replace('<span class="step">Invent ', '<span class="step">Придумать ')
    h = h.replace('<span class="step">AI picks ', '<span class="step">Выбор AI ')
    h = h.replace('id="total">Total 0 &middot; 3&ndash;4 is the sweet spot</span>', 'id="total">Всего 0 &middot; оптимум 3&ndash;4</span>')
    h = h.replace('id="copy" type="button">Copy prompt</button>', 'id="copy" type="button">Скопировать промпт</button>')
    h = h.replace('<span class="glabel">Great for</span>', '<span class="glabel">Подходит для</span>')
    h = h.replace('<span class="glabel">Jump to</span>', '<span class="glabel">Перейти к</span>')

    # goal buttons
    for g, ru in GOALS.items():
        h = re.sub(r'(<button type="button" class="goal" aria-pressed="false" data-goal="%s">)[^<]*(</button>)' % g,
                   lambda m: m.group(1) + esc(ru) + m.group(2), h)

    # chips
    def chip(m):
        cat = html.unescape(m.group(1))
        return '<button type="button" class="chip" data-cat="%s" style="%s">%s</button>' % (
            esc(CATS[cat]), m.group(2), esc(CATS[cat]))
    h = re.sub(r'<button type="button" class="chip" data-cat="([^"]*)" style="([^"]*)">[^<]*</button>', chip, h)

    # banner default
    h = h.replace('&#10003; Copied! Now paste it into the chat to start your session.',
                  '&#10003; Скопировано! Вставьте промпт в чат, чтобы начать сессию.')

    # sections + group headers
    def sec(m):
        cat = html.unescape(m.group(1))
        return '<section data-cat="%s" style="%s"><h2>%s<span class="cnt">' % (
            esc(CATS[cat]), m.group(2), esc(CATS[cat]))
    h = re.sub(r'<section data-cat="([^"]*)" style="([^"]*)"><h2>[^<]*<span class="cnt">', sec, h)

    def grp(m):
        t = html.unescape(m.group(1))
        return '<h2 class="grouphdr" style="%s">%s</h2>' % (m.group(2), esc(GROUPS[t]))
    h = re.sub(r'<h2 class="grouphdr" style="([^"]*)">([^<]*)</h2>',
               lambda m: '<h2 class="grouphdr" style="%s">%s</h2>' % (m.group(1), esc(GROUPS[html.unescape(m.group(2))])), h)

    # cards
    out = []
    pos = 0
    for m in re.finditer(r'<label class="tech[^"]*".*?</label>', h, flags=re.S):
        out.append(h[pos:m.start()])
        out.append(ru_label(m.group(0)))
        pos = m.end()
    out.append(h[pos:])
    h = "".join(out)

    h = h.replace('<footer>BMad Method &middot; Brainstorming</footer>',
                  '<footer>BMad Method &middot; Брейнсторминг</footer>')

    # ---- JS ----
    js_old_start = h.rindex('<script>\n(function(){')
    js_old_end = h.rindex('</script>')
    js = r'''<script>
(function(){
  var $ = function(id){ return document.getElementById(id); };
  var all = Array.prototype.slice;
  var boxes = all.call(document.querySelectorAll('input[type=checkbox]'));
  var techBoxes = boxes.filter(function(b){ return b.dataset.name; });
  var inventBoxes = boxes.filter(function(b){ return b.dataset.invent; });
  var header = document.querySelector('header');
  var sections = all.call(document.querySelectorAll('section'));
  var state = { mode: 'Facilitator', rand: 0, inv: 0, ai: 0 };
  var MAX_EXTRA = 10;
  var MODE_RU = {
    'Facilitator': 'Фасилитатор',
    'Creative Partner': 'Креативный партнёр',
    'Ideate for me': 'Придумай за меня'
  };
  var MODE_HINTS = {
    'Facilitator': 'Внешний драйвер для ваших идей — я подталкиваю и задаю вопросы, но идеи не подсказываю.',
    'Creative Partner': 'Придумываем вместе — я веду и тоже предлагаю идеи, с пометкой, чья идея.',
    'Ideate for me': 'Я провожу сессию целиком сам, показываю результат и предлагаю продолжить.'
  };
  function setHint(){ $('modehint').textContent = MODE_HINTS[state.mode] || ''; }

  function plural(n, one, few, many){
    n = Math.abs(n) % 100; var n1 = n % 10;
    if (n > 10 && n < 20) return many;
    if (n1 > 1 && n1 < 5) return few;
    if (n1 === 1) return one;
    return many;
  }

  var themeBtn = $('theme');
  function setThemeIcon(){ themeBtn.textContent = document.documentElement.getAttribute('data-theme') === 'dark' ? '☀' : '☾'; }
  themeBtn.addEventListener('click', function(){
    var next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', next);
    try { localStorage.setItem('bmad-theme', next); } catch(e){}
    setThemeIcon();
  });

  all.call(document.querySelectorAll('.mode')).forEach(function(b){
    b.addEventListener('click', function(){
      all.call(document.querySelectorAll('.mode')).forEach(function(m){ m.classList.remove('on'); m.setAttribute('aria-pressed', 'false'); });
      b.classList.add('on');
      b.setAttribute('aria-pressed', 'true');
      state.mode = b.dataset.mode;
      setHint();
    });
  });

  all.call(document.querySelectorAll('[data-step]')).forEach(function(btn){
    btn.addEventListener('click', function(){
      var k = btn.dataset.step, d = parseInt(btn.dataset.d, 10);
      state[k] = Math.max(0, state[k] + d);
      update();
    });
  });

  all.call(document.querySelectorAll('.chip')).forEach(function(chip){
    chip.addEventListener('click', function(){
      var sec = null;
      for (var i = 0; i < sections.length; i++){ if (sections[i].dataset.cat === chip.dataset.cat){ sec = sections[i]; break; } }
      if (!sec){ return; }
      var off = getComputedStyle(header).position === 'sticky' ? header.offsetHeight : 0;
      var top = sec.getBoundingClientRect().top + window.pageYOffset - off - 8;
      window.scrollTo({ top: top, behavior: 'smooth' });
    });
  });

  boxes.forEach(function(b){ b.addEventListener('change', function(){
    // дубликаты классики (верхняя секция + родная категория) держим синхронно
    if (b.dataset.name){
      techBoxes.forEach(function(o){ if (o !== b && o.dataset.name === b.dataset.name) { o.checked = b.checked; } });
    }
    update();
  }); });

  function checkedTech(){
    var seen = {}, out = [];
    techBoxes.forEach(function(b){
      if (!b.checked || seen[b.dataset.name]) { return; }
      seen[b.dataset.name] = 1;
      out.push(b);
    });
    return out;
  }
  function checkedInvent(){ return inventBoxes.filter(function(b){ return b.checked; }); }

  function update(){
    var cards = checkedInvent().length;
    var pool = randomPool().length;
    if (state.rand > pool) { state.rand = pool; }
    if (state.inv > MAX_EXTRA) { state.inv = MAX_EXTRA; }
    if (state.ai > MAX_EXTRA) { state.ai = MAX_EXTRA; }
    $('pickN').textContent = checkedTech().length;
    $('randN').textContent = state.rand;
    $('invN').textContent = state.inv + cards;
    $('aiN').textContent = state.ai;
    var total = checkedTech().length + state.rand + state.inv + cards + state.ai;
    var t = $('total');
    t.textContent = 'Всего ' + total + ' · оптимум 3–4';
    t.classList.toggle('warn', total > 5);
  }

  var goalBtns = all.call(document.querySelectorAll('.goal'));
  function activeGoals(){ return goalBtns.filter(function(b){ return b.classList.contains('on'); }).map(function(b){ return b.dataset.goal; }); }
  function applyFilter(){
    var act = activeGoals();
    all.call(document.querySelectorAll('label.tech')).forEach(function(lab){
      var inp = lab.querySelector('input');
      if (inp.dataset.invent){ return; }
      var good = (inp.dataset.good || '').split('|');
      // выбранные карточки остаются видимыми, даже если не подходят под фильтр
      var show = !act.length || inp.checked || act.some(function(g){ return good.indexOf(g) >= 0; });
      lab.classList.toggle('hidden', !show);
    });
    update();
  }
  goalBtns.forEach(function(b){ b.addEventListener('click', function(){
    b.classList.toggle('on');
    b.setAttribute('aria-pressed', b.classList.contains('on') ? 'true' : 'false');
    applyFilter();
  }); });

  function randomPool(){
    var picked = {};
    checkedTech().forEach(function(b){ picked[b.dataset.name] = 1; });
    var act = activeGoals();
    return techBoxes.filter(function(b){
      if (b.checked || b.dataset.lead || picked[b.dataset.name]) { return false; }
      if (act.length){
        var good = (b.dataset.good || '').split('|');
        if (!act.some(function(g){ return good.indexOf(g) >= 0; })) { return false; }
      }
      return true;
    });
  }

  function sample(arr, n){
    var a = arr.slice(), out = [];
    while (out.length < n && a.length){ out.push(a.splice(Math.floor(Math.random() * a.length), 1)[0]); }
    return out;
  }

  function compose(){
    var picks = checkedTech().map(function(b){ return { n: b.dataset.name, c: b.dataset.cat, d: b.dataset.desc, r: false }; });
    var rnd = sample(randomPool(), state.rand).map(function(b){ return { n: b.dataset.name, c: b.dataset.cat, d: b.dataset.desc, r: true }; });
    var techs = picks.concat(rnd);
    var L = ["Запусти мою сессию брейнсторминга.", "", 'Режим ведения: ' + (MODE_RU[state.mode] || state.mode) + '.'];
    if (techs.length){
      L.push("", 'Техники:');
      techs.forEach(function(t, i){
        L.push((i + 1) + '.' + (t.r ? ' (случайный выбор)' : '') + ' ' + t.n + ' — ' + t.c);
        L.push('   ' + t.d);
      });
    }
    var extra = [];
    if (state.inv > 0){
      extra.push('придумай ' + state.inv + ' ' + plural(state.inv, 'новую технику', 'новые техники', 'новых техник') + ' на ходу');
    }
    checkedInvent().forEach(function(b){
      extra.push('придумай одну новую технику в духе категории «' + b.dataset.invent + '»');
    });
    if (state.ai > 0){
      extra.push('выбери сам ещё ' + state.ai + ' ' + plural(state.ai, 'технику', 'техники', 'техник') + ' под мою цель');
    }
    if (extra.length){ L.push("", 'Затем: ' + extra.join('; и ') + '.'); }
    if (!techs.length && !extra.length){
      L.push("", state.mode === 'Ideate for me'
        ? 'Проведи сессию целиком сам — выбери техники, сгенерируй идеи и покажи результат.'
        : 'Помоги выбрать 3–4 техники для старта.');
    }
    return L.join('\n');
  }

  function fallbackCopy(t){
    var ta = document.createElement('textarea');
    ta.value = t; ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.appendChild(ta); ta.focus(); ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch(e){ ok = false; }
    document.body.removeChild(ta);
    return ok;
  }

  function flash(ok, text){
    var b = $('banner');
    b.classList.toggle('fail', !ok);
    b.innerHTML = ok
      ? '✓ Скопировано! Вставьте промпт в чат, чтобы начать сессию.'
      : '⚠ Не удалось скопировать — скопируйте текст вручную и вставьте в чат.';
    b.classList.add('show');
    setTimeout(function(){ b.classList.remove('show'); }, 4500);
    if (!ok){ window.prompt('Скопируйте это и вставьте в чат:', text); }
  }

  $('copy').addEventListener('click', function(){
    var text = compose();
    if (navigator.clipboard && navigator.clipboard.writeText){
      navigator.clipboard.writeText(text).then(
        function(){ flash(true, text); },
        function(){ flash(fallbackCopy(text), text); }
      );
    } else { flash(fallbackCopy(text), text); }
  });

  setHint();
  setThemeIcon();
  update();
})();'''
    h = h[:js_old_start] + js + h[js_old_end:]

    DST.write_text(h, encoding="utf-8")
    print("written", DST, len(h))


if __name__ == "__main__":
    main()
