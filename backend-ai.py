<!DOCTYPE html>
<html lang="mk">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Матурко — Подготовка за Државна матура</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Lora:ital,wght@0,600;0,700;1,400&family=Merriweather:wght@700;900&display=swap" rel="stylesheet">
  <script>
    tailwind.config = {
      theme: {
        extend: {
          colors: {
            cream: '#F3ECE1',
            creamSoft: '#FAF6F0',
            sage: '#5C6755',
            sageDark: '#454F3F',
            sageMuted: '#7A8671',
            sageMist: '#DDE3D7',
            ink: '#26231F',
            inkSoft: '#5A554E',
            rule: '#C8BFB0'
          },
          fontFamily: {
            sans: ['Inter', 'system-ui', 'sans-serif'],
            serif: ['Lora', 'Merriweather', 'Georgia', 'serif'],
            display: ['Merriweather', 'Lora', 'Georgia', 'serif']
          }
        }
      }
    }
  </script>
  <style>
    html {
      scroll-behavior: smooth;
      background-color: #F3ECE1;
      color: #26231F;
    }
    body {
      background-color: #F3ECE1;
      color: #26231F;
      font-family: 'Inter', system-ui, sans-serif;
      -webkit-font-smoothing: antialiased;
    }
    .font-display-cafe {
      font-family: 'Merriweather', 'Lora', Georgia, serif;
      letter-spacing: -0.02em;
    }
    .font-editorial {
      font-family: 'Lora', Georgia, serif;
    }
    .lined-paper {
      background-color: #FAF6F0;
      background-image: linear-gradient(to bottom, transparent 31px, rgba(92, 103, 85, 0.16) 32px);
      background-size: 100% 32px;
      line-height: 32px;
      padding-top: 8px;
      tab-size: 4;
      -moz-tab-size: 4;
    }
    ::-webkit-scrollbar {
      width: 6px;
      height: 6px;
    }
    ::-webkit-scrollbar-track {
      background: #F3ECE1;
    }
    ::-webkit-scrollbar-thumb {
      background: #C8BFB0;
      border-radius: 999px;
    }
    ::-webkit-scrollbar-thumb:hover {
      background: #7A8671;
    }
    .no-scrollbar::-webkit-scrollbar {
      display: none;
    }
    .no-scrollbar {
      -ms-overflow-style: none;
      scrollbar-width: none;
    }

    #print-area {
      display: none;
    }
    @media print {
      body * {
        visibility: hidden;
      }
      #app-shell, #modal-root, #toast-root {
        display: none !important;
      }
      #print-area, #print-area * {
        visibility: visible;
      }
      #print-area {
        display: block !important;
        position: absolute;
        left: 0;
        top: 0;
        width: 100%;
        background: #FFFFFF !important;
        color: #000000 !important;
        font-family: 'Inter', Arial, sans-serif;
        font-size: 11pt;
        line-height: 1.45;
      }
      .print-page-break {
        page-break-before: always;
        break-before: page;
      }
      .print-avoid-break {
        page-break-inside: avoid;
        break-inside: avoid;
      }
      .omr-print-bubble {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 18px;
        height: 18px;
        border: 1.4px solid #000000;
        border-radius: 9999px;
        font-size: 8pt;
        font-weight: 600;
        margin-right: 6px;
      }
      .essay-print-line {
        border-bottom: 1px solid #444444;
        height: 26px;
        width: 100%;
      }
    }
  </style>
</head>
<body class="min-h-screen flex flex-col selection:bg-sageMist selection:text-ink">

  <div id="app-shell" class="min-h-screen flex flex-col"></div>
  <div id="modal-root"></div>
  <div id="toast-root" class="fixed bottom-5 right-5 z-50 flex flex-col gap-2 pointer-events-none"></div>
  <div id="print-area"></div>

  <script>
    /*************************************************************************
     * 1. INTERNATIONALIZATION (MK / SQ / TR / EN)
     *************************************************************************/
    const UI_STRINGS = {
      mk: {
        appName: 'Матурко',
        appTagline: 'Државна матура',
        guestBadge: 'Гостин',
        heroTitle: 'Матурко',
        heroSubtitle: 'Мирна и структурирана подготовка за Државна матура.',
        totalMasteryLine: 'Вкупно совладани: {done} од {total} теми низ сите предмети',
        heroCta: 'Започни со учење',
        motherTongueGroup: 'Мајчин јазик',
        electiveGroup: 'Изборен екстерен предмет',
        completedTopicsText: '{done}/{total} теми',
        guestLockMsg: 'Најави се за да можеш да го користиш овој дел',
        signInBtn: 'Најави се',
        backToSubjects: '← Сите предмети',
        tabTheory: '1. ТЕОРИЈА',
        tabTheoryMath: '1. ТЕОРИЈА И ЗАДАЧИ',
        tabTest: '2. ТЕСТ',
        tabEssay: '3. ЕСЕЈ',
        tabSimLang: '4. МАТУРА СИМУЛАЦИЈА',
        tabSimMath: '3. МАТУРА СИМУЛАЦИЈА',
        tabSavedLang: '5. МОИ ЗАЧУВАНИ',
        tabSavedMath: '4. МОИ ЗАЧУВАНИ',
        filterAllTopics: 'Сите теми',
        filterIncomplete: 'Само некомплетирани',
        markCompleted: 'Означи како комплетирано',
        completedDone: 'Комплетирано ✓',
        backToTopicList: '← Назад кон темите',
        backToTestReview: '← Назад кон преглед на тестот',
        testSetupTitle: 'Тест за вежбање',
        testSetupDesc: 'Прашања од официјалните матурски тестови (matura.gov.mk). Без временско ограничување.',
        questionCountLabel: 'Број на прашања',
        topicSelectionLabel: 'Теми',
        allTopicsOption: 'Сите теми',
        customTopicsOption: 'Избери конкретни теми',
        startTestBtn: 'Започни тест',
        selectAtLeastOneTopic: 'Избери барем една тема.',
        exitFocusBtn: '← Излези',
        questionOf: '{current} / {total}',
        prevQuestion: '← Претходно',
        nextQuestion: 'Следно →',
        finishTestBtn: 'Заврши тест',
        multiSelectHint: 'Избери 2 точни одговори',
        fillInPlaceholder: 'Твојот одговор...',
        yourAnswer: 'Твој одговор',
        correctAnswer: 'Точен одговор',
        unansweredLabel: 'Неодговорено',
        viewDerivation: 'Погледни постапка',
        hideDerivation: 'Сокриј постапка',
        testResultsTitle: 'Резултати од тестот',
        scoreLabel: 'Поени',
        onlyIncorrectBtn: 'Прикажи само погрешни',
        allQuestionsBtn: 'Сите прашања',
        noIncorrectMsg: 'Нема погрешни прашања — одлично сработено!',
        saveTestBtn: 'Зачувај тест',
        savedSuccess: 'Зачувано',
        newTestBtn: 'Нов тест',
        essayGuidelinesTitle: 'Упатство за есеј',
        essayRuleWords: 'Должина: 300 – 400 зборови.',
        essayRuleParts: '3 јасно одвоени дела (Вовед, Разработка, Заклучок) во нов ред со вовлекување (Tab или > 2 празни места).',
        essayRuleRatio: 'Сооднос: Вовед ~20–30%, Разработка ~60–70%, Заклучок ~10–20%.',
        essayOutlinesTitle: 'Примери со план за есеј',
        essayEditorTitle: 'Напиши и провери есеј',
        essayTopicSelect: 'Тема за есеј',
        essayTitleInputPlaceholder: 'Наслов за зачувување...',
        essayPlaceholder: '    Започни го воведот со вовлечен прв ред (притисни Tab)...\n    Во новиот ред започни ја разработката со вовлекување...\n    Во последниот дел напиши го заклучокот со вовлекување...',
        wordCountLabel: 'Зборови',
        partsDetectedLabel: 'Делови',
        checkEssayBtn: 'Провери есеј',
        saveEssayBtn: 'Зачувај есеј',
        essayFeedbackTitle: 'Анализа на есејот',
        essayIntro: 'Вовед',
        essayBody: 'Разработка',
        essayConclusion: 'Заклучок',
        essayStatusGood: 'Во рамка',
        essayStatusWarn: 'Прилагоди',
        simBriefingTitle: 'Матура симулација',
        simRuleTime: 'Времетраење: 240 минути (4 часа) со автоматско предавање.',
        simRuleContentLang: 'Целосен тест од официјални матурски испити (matura.gov.mk) + задолжителен есеј.',
        simRuleContentMath: 'Целосен тест од официјални матурски испити (matura.gov.mk) со избор и дополнување.',
        startSimBtn: 'Започни симулација (240 мин)',
        printTestBtn: 'Печати тест',
        finishSimBtn: 'Заврши симулација',
        part1Test: 'Дел 1: Тест',
        part2Essay: 'Дел 2: Есеј',
        omrToggleBtn: 'OMR Лист',
        omrGuideBtn: 'Како се пополнува OMR лист?',
        omrSheetTitle: 'OMR Лист',
        omrOpenBoxLabel: 'Дополнување',
        saveSimBtn: 'Зачувај симулација',
        simResultsTitle: 'Резултати од Матура симулација',
        dicGradeLabel: 'Оцена (ДИЦ)',
        dicPercentileLabel: 'Перцентил',
        percentileSuffix: '{p}. перцентил',
        submittedEssayLabel: 'Предаден есеј',
        quizNavTitle: 'Quiz navigation',
        quizNavLegendCorrect: '100% точно',
        quizNavLegendPartial: 'Делумно точно',
        quizNavLegendWrong: 'Грешно',
        quizNavActiveHint: 'Кликни број за брз скок',
        printModalTitle: 'Опции за печатење',
        printIncludeOmr: 'Вклучи OMR лист за одговори (на посебна страница)',
        printIncludeEssay: 'Вклучи линиран лист за есеј (на посебна страница)',
        printNowBtn: 'Печати сега',
        cancelBtn: 'Откажи',
        omrGuideTitle: 'Како правилно се пополнува OMR лист?',
        omrGuideStep1: 'Користи исклучиво црно или темно сино пенкало (не молив или фломастер).',
        omrGuideStep2: 'Целосно и рамномерно обој го кругчето со буквата на точниот одговор.',
        omrGuideStep3: 'Не користи штиклирање (✓), крвче (✕), точки или делумно боење.',
        omrGuideStep4: 'За прашања со дополнување, одговорот се запишува во рамката/тетратката, а оценувачот ги внесува поените во OMR полињата.',
        omrCorrectLabel: 'Правилно',
        omrIncorrectLabel: 'Неправилно',
        savedTestsTab: 'ТЕСТ',
        savedEssaysTab: 'ЕСЕЈ',
        savedSimTab: 'МАТУРА СИМУЛАЦИЈА',
        noSavedTests: 'Нема зачувани тестови за овој предмет.',
        noSavedEssays: 'Нема зачувани есеи за овој предмет.',
        noSavedSims: 'Нема зачувани матура симулации за овој предмет.',
        reviewBtn: 'Преглед',
        retakeBtn: 'Решавај повторно',
        openInEditorBtn: 'Отвори',
        renameBtn: 'Преименувај',
        deleteBtn: 'Избриши',
        accountModalTitle: 'Профил',
        accountDemoTitle: 'Демо профил (Марко Петровски)',
        accountDemoDesc: 'Претходно пополнети теми, зачувани тестови, есеи и симулации.',
        switchToDemoBtn: 'Користи Демо профил',
        resetDemoBtn: 'Ресетирај демо податоци',
        accountPersonalTitle: 'Личен локален профил',
        namePlaceholder: 'Име и презиме',
        emailPlaceholder: 'Е-пошта',
        saveProfileBtn: 'Зачувај и најави се',
        accountGuestTitle: 'Гостин',
        accountGuestDesc: 'Слободен пристап до лекции, тестови, есеи и симулации, без следење на напредок и зачувување.',
        switchToGuestBtn: 'Продолжи како гостин',
        closeBtn: 'Затвори'
      },
      sq: {
        appName: 'Матурко',
        appTagline: 'Matura Shtetërore',
        guestBadge: 'Mysafir',
        heroTitle: 'Матурко',
        heroSubtitle: 'Përgatitje e qetë dhe e strukturuar për Maturën Shtetërore.',
        totalMasteryLine: 'Përfunduar gjithsej: {done} nga {total} tema në të gjitha lëndët',
        heroCta: 'Fillo të mësosh',
        motherTongueGroup: 'Gjuha amtare',
        electiveGroup: 'Lëndë zgjedhore eksterne',
        completedTopicsText: '{done}/{total} tema',
        guestLockMsg: 'Kyçu për të përdorur këtë pjesë',
        signInBtn: 'Kyçu',
        backToSubjects: '← Të gjitha lëndët',
        tabTheory: '1. TEORIA',
        tabTheoryMath: '1. TEORIA DHE DETYRAT',
        tabTest: '2. TEST',
        tabEssay: '3. ESE',
        tabSimLang: '4. SIMULIM MATURE',
        tabSimMath: '3. SIMULIM MATURE',
        tabSavedLang: '5. TË RUAJTURAT E MIA',
        tabSavedMath: '4. TË RUAJTURAT E MIA',
        filterAllTopics: 'Të gjitha temat',
        filterIncomplete: 'Vetëm të papërfunduara',
        markCompleted: 'Shëno si të përfunduar',
        completedDone: 'E përfunduar ✓',
        backToTopicList: '← Kthehu te temat',
        backToTestReview: '← Kthehu te rishikimi',
        testSetupTitle: 'Test për ushtrim',
        testSetupDesc: 'Pyetje nga testet zyrtare të maturës (matura.gov.mk). Pa kufizim kohor.',
        questionCountLabel: 'Numri i pyetjeve',
        topicSelectionLabel: 'Temat',
        allTopicsOption: 'Të gjitha temat',
        customTopicsOption: 'Zgjidh tema specifike',
        startTestBtn: 'Fillo testin',
        selectAtLeastOneTopic: 'Zgjidh të paktën një temë.',
        exitFocusBtn: '← Dil',
        questionOf: '{current} / {total}',
        prevQuestion: '← E mëparshme',
        nextQuestion: 'Tjetra →',
        finishTestBtn: 'Përfundo testin',
        multiSelectHint: 'Zgjidh 2 përgjigje të sakta',
        fillInPlaceholder: 'Përgjigjja jote...',
        yourAnswer: 'Përgjigjja jote',
        correctAnswer: 'Përgjigjja e saktë',
        unansweredLabel: 'Pa përgjigje',
        viewDerivation: 'Shiko zgjidhjen',
        hideDerivation: 'Fshih zgjidhjen',
        testResultsTitle: 'Rezultatet e testit',
        scoreLabel: 'Pikët',
        onlyIncorrectBtn: 'Shfaq vetëm të gabuarat',
        allQuestionsBtn: 'Të gjitha pyetjet',
        noIncorrectMsg: 'Asnjë përgjigje e gabuar — shkëlqyeshëm!',
        saveTestBtn: 'Ruaj testin',
        savedSuccess: 'U ruajt',
        newTestBtn: 'Test i ri',
        essayGuidelinesTitle: 'Udhëzime për esenë',
        essayRuleWords: 'Gjatësia: 300 – 400 fjalë.',
        essayRuleParts: '3 pjesë të ndara (Hyrja, Zhvillimi, Përfundimi) në rresht të ri me kryeradhë (Tab ose > 2 hapësira).',
        essayRuleRatio: 'Raporti: Hyrja ~20–30%, Zhvillimi ~60–70%, Përfundimi ~10–20%.',
        essayOutlinesTitle: 'Shembuj me plan eseje',
        essayEditorTitle: 'Shkruaj dhe kontrollo esenë',
        essayTopicSelect: 'Tema e esesë',
        essayTitleInputPlaceholder: 'Titulli për ruajtje...',
        essayPlaceholder: '    Fillo hyrjen me kryeradhë (shtyp Tab)...\n    Në rresht të ri fillo zhvillimin me kryeradhë...\n    Në pjesën e fundit shkruaj përfundimin me kryeradhë...',
        wordCountLabel: 'Fjalë',
        partsDetectedLabel: 'Pjesë',
        checkEssayBtn: 'Kontrollo esenë',
        saveEssayBtn: 'Ruaj esenë',
        essayFeedbackTitle: 'Analiza e esesë',
        essayIntro: 'Hyrja',
        essayBody: 'Zhvillimi',
        essayConclusion: 'Përfundimi',
        essayStatusGood: 'Në kornizë',
        essayStatusWarn: 'Rregullo',
        simBriefingTitle: 'Simulim mature',
        simRuleTime: 'Kohëzgjatja: 240 minuta (4 orë) me dorëzim automatik.',
        simRuleContentLang: 'Test i plotë nga testet zyrtare të maturës (matura.gov.mk) + ese e detyrueshme.',
        simRuleContentMath: 'Test i plotë nga testet zyrtare të maturës (matura.gov.mk).',
        startSimBtn: 'Fillo simulimin (240 min)',
        printTestBtn: 'Printo testin',
        finishSimBtn: 'Përfundo simulimin',
        part1Test: 'Pjesa 1: Testi',
        part2Essay: 'Pjesa 2: Eseja',
        omrToggleBtn: 'Fleta OMR',
        omrGuideBtn: 'Si plotësohet fleta OMR?',
        omrSheetTitle: 'Fleta OMR',
        omrOpenBoxLabel: 'Plotësim',
        saveSimBtn: 'Ruaj simulimin',
        simResultsTitle: 'Rezultatet e simulimit të Maturës',
        dicGradeLabel: 'Nota (QSHP)',
        dicPercentileLabel: 'Percentili',
        percentileSuffix: 'Percentili {p}.',
        submittedEssayLabel: 'Eseja e dorëzuar',
        quizNavTitle: 'Quiz navigation',
        quizNavLegendCorrect: '100% saktë',
        quizNavLegendPartial: 'Pjesërisht saktë',
        quizNavLegendWrong: 'Gabim',
        quizNavActiveHint: 'Kliko numrin për kalim të shpejtë',
        printModalTitle: 'Opsionet e printimit',
        printIncludeOmr: 'Përfshi fletën OMR për përgjigje (në faqe të veçantë)',
        printIncludeEssay: 'Përfshi fletën me vija për ese (në faqe të veçantë)',
        printNowBtn: 'Printo tani',
        cancelBtn: 'Anulo',
        omrGuideTitle: 'Si plotësohet saktë fleta OMR?',
        omrGuideStep1: 'Përdor vetëm stilolaps të zi ose blu të errët (jo laps ose flomaster).',
        omrGuideStep2: 'Ngjyros plotësisht dhe në mënyrë të barabartë rrethin me shkronjën e përgjigjes së saktë.',
        omrGuideStep3: 'Mos përdor shenja (✓), kryq (✕), pika ose ngjyrosje të pjesshme.',
        omrGuideStep4: 'Për pyetjet me plotësim, përgjigjja shkruhet në fletoren e testit, ndërsa vlerësuesi shënon pikët në kutitë OMR.',
        omrCorrectLabel: 'Saktë',
        omrIncorrectLabel: 'Gabim',
        savedTestsTab: 'TEST',
        savedEssaysTab: 'ESE',
        savedSimTab: 'SIMULIM MATURE',
        noSavedTests: 'Nuk ka teste të ruajtura për këtë lëndë.',
        noSavedEssays: 'Nuk ka ese të ruajtura për këtë lëndë.',
        noSavedSims: 'Nuk ka simulime të ruajtura për këtë lëndë.',
        reviewBtn: 'Rishiko',
        retakeBtn: 'Zgjidh përsëri',
        openInEditorBtn: 'Hap',
        renameBtn: 'Riemërto',
        deleteBtn: 'Fshi',
        accountModalTitle: 'Profili',
        accountDemoTitle: 'Profil Demo (Марко Петровски)',
        accountDemoDesc: 'Tema të përfunduara paraprakisht, teste, ese dhe simulime të ruajtura.',
        switchToDemoBtn: 'Përdor profilin Demo',
        resetDemoBtn: 'Rivendos të dhënat demo',
        accountPersonalTitle: 'Profil personal lokal',
        namePlaceholder: 'Emri dhe mbiemri',
        emailPlaceholder: 'Email',
        saveProfileBtn: 'Ruaj dhe kyçu',
        accountGuestTitle: 'Mysafir',
        accountGuestDesc: 'Qasje e lirë në mësime, teste, ese dhe simulime, pa ruajtje të progresit.',
        switchToGuestBtn: 'Vazhdo si mysafir',
        closeBtn: 'Mbyll'
      },
      tr: {
        appName: 'Матурко',
        appTagline: 'Devlet Olgunluk Sınavı',
        guestBadge: 'Misafir',
        heroTitle: 'Матурко',
        heroSubtitle: 'Devlet Olgunluk Sınavı için sakin ve düzenli hazırlık.',
        totalMasteryLine: 'Toplam tamamlanan: Tüm derslerde {done} / {total} konu',
        heroCta: 'Çalışmaya başla',
        motherTongueGroup: 'Ana Dil',
        electiveGroup: 'Seçmeli Dış Ders',
        completedTopicsText: '{done}/{total} konu',
        guestLockMsg: 'Bu bölümü kullanmak için giriş yapın',
        signInBtn: 'Giriş yap',
        backToSubjects: '← Tüm dersler',
        tabTheory: '1. TEORİ',
        tabTheoryMath: '1. TEORİ VE PROBLEMLER',
        tabTest: '2. TEST',
        tabEssay: '3. KOMPOZİSYON',
        tabSimLang: '4. SINAV SİMÜLASYONU',
        tabSimMath: '3. SINAV SİMÜLASYONU',
        tabSavedLang: '5. KAYITLARIM',
        tabSavedMath: '4. KAYITLARIM',
        filterAllTopics: 'Tüm konular',
        filterIncomplete: 'Sadece tamamlanmayanlar',
        markCompleted: 'Tamamlandı olarak işaretle',
        completedDone: 'Tamamlandı ✓',
        backToTopicList: '← Konulara dön',
        backToTestReview: '← İncelemeye dön',
        testSetupTitle: 'Alıştırma testi',
        testSetupDesc: 'Resmi matura sınavlarından (matura.gov.mk) sorular. Süre sınırı yoktur.',
        questionCountLabel: 'Soru sayısı',
        topicSelectionLabel: 'Konular',
        allTopicsOption: 'Tüm konular',
        customTopicsOption: 'Belirli konuları seç',
        startTestBtn: 'Testi başlat',
        selectAtLeastOneTopic: 'En az bir konu seçin.',
        exitFocusBtn: '← Çıkış',
        questionOf: '{current} / {total}',
        prevQuestion: '← Önceki',
        nextQuestion: 'Sonraki →',
        finishTestBtn: 'Testi bitir',
        multiSelectHint: '2 doğru cevap seçin',
        fillInPlaceholder: 'Cevabınız...',
        yourAnswer: 'Sizin cevabınız',
        correctAnswer: 'Doğru cevap',
        unansweredLabel: 'Boş bırakıldı',
        viewDerivation: 'Çözümü göster',
        hideDerivation: 'Çözümü gizle',
        testResultsTitle: 'Test sonuçları',
        scoreLabel: 'Puan',
        onlyIncorrectBtn: 'Sadece yanlışları göster',
        allQuestionsBtn: 'Tüm sorular',
        noIncorrectMsg: 'Yanlış cevap yok — tebrikler!',
        saveTestBtn: 'Testi kaydet',
        savedSuccess: 'Kaydedildi',
        newTestBtn: 'Yeni test',
        essayGuidelinesTitle: 'Kompozisyon kılavuzu',
        essayRuleWords: 'Kelime sayısı: 300 – 400 kelime.',
        essayRuleParts: 'Yeni satırda satır başı girintisiyle (Tab veya > 2 boşluk) ayrılmış 3 bölüm (Giriş, Gelişme, Sonuç).',
        essayRuleRatio: 'Oran: Giriş ~%20–30, Gelişme ~%60–70, Sonuç ~%10–20.',
        essayOutlinesTitle: 'Kompozisyon planı örnekleri',
        essayEditorTitle: 'Kompozisyon yaz ve kontrol et',
        essayTopicSelect: 'Kompozisyon konusu',
        essayTitleInputPlaceholder: 'Kayıt başlığı...',
        essayPlaceholder: '    Giriş bölümüne satır başı girintisiyle başlayın (Tab tuşuna basın)...\n    Yeni satırda girintiyle gelişme bölümüne geçin...\n    Son bölümde girintiyle sonucu yazın...',
        wordCountLabel: 'Kelime',
        partsDetectedLabel: 'Bölüm',
        checkEssayBtn: 'Kompozisyonu kontrol et',
        saveEssayBtn: 'Kompozisyonu kaydet',
        essayFeedbackTitle: 'Kompozisyon analizi',
        essayIntro: 'Giriş',
        essayBody: 'Gelişme',
        essayConclusion: 'Sonuç',
        essayStatusGood: 'Uygun',
        essayStatusWarn: 'Düzenle',
        simBriefingTitle: 'Sınav simülasyonu',
        simRuleTime: 'Süre: 240 dakika (4 saat), süre dolduğunda otomatik teslim edilir.',
        simRuleContentLang: 'Resmi matura sınavlarından (matura.gov.mk) tam test + zorunlu kompozisyon.',
        simRuleContentMath: 'Resmi matura sınavlarından (matura.gov.mk) tam test.',
        startSimBtn: 'Simülasyonu başlat (240 dk)',
        printTestBtn: 'Testi yazdır',
        finishSimBtn: 'Simülasyonu bitir',
        part1Test: 'Bölüm 1: Test',
        part2Essay: 'Bölüm 2: Kompozisyon',
        omrToggleBtn: 'OMR Formu',
        omrGuideBtn: 'OMR formu nasıl doldurulur?',
        omrSheetTitle: 'OMR Formu',
        omrOpenBoxLabel: 'Doldurma',
        saveSimBtn: 'Simülasyonu kaydet',
        simResultsTitle: 'Sınav Simülasyonu Sonuçları',
        dicGradeLabel: 'Not (DIC)',
        dicPercentileLabel: 'Yüzdelik Dilim',
        percentileSuffix: '{p}. yüzdelik',
        submittedEssayLabel: 'Teslim edilen kompozisyon',
        quizNavTitle: 'Quiz navigation',
        quizNavLegendCorrect: '%100 doğru',
        quizNavLegendPartial: 'Kısmen doğru',
        quizNavLegendWrong: 'Yanlış',
        quizNavActiveHint: 'Hızlı geçiş için numaraya tıklayın',
        printModalTitle: 'Yazdırma seçenekleri',
        printIncludeOmr: 'OMR cevap formunu dahil et (ayrı sayfada)',
        printIncludeEssay: 'Çizgili kompozisyon kağıdını dahil et (ayrı sayfada)',
        printNowBtn: 'Şimdi yazdır',
        cancelBtn: 'İptal',
        omrGuideTitle: 'OMR optik formu nasıl doğru doldurulur?',
        omrGuideStep1: 'Yalnızca siyah veya koyu mavi tükenmez kalem kullanın (kurşun kalem veya keçeli kalem kullanmayın).',
        omrGuideStep2: 'Doğru cevabın harfini içeren daireyi tamamen ve taşmadan doldurun.',
        omrGuideStep3: 'Tik (✓), çarpı (✕), nokta veya yarım boyama yapmayın.',
        omrGuideStep4: 'Açık uçlu sorularda cevap kitapçığa yazılır, değerlendirici puanı OMR kutucuklarına işler.',
        omrCorrectLabel: 'Doğru',
        omrIncorrectLabel: 'Yanlış',
        savedTestsTab: 'TEST',
        savedEssaysTab: 'KOMPOZİSYON',
        savedSimTab: 'SINAV SİMÜLASYONU',
        noSavedTests: 'Bu ders için kayıtlı test yok.',
        noSavedEssays: 'Bu ders için kayıtlı kompozisyon yok.',
        noSavedSims: 'Bu ders için kayıtlı sınav simülasyonu yok.',
        reviewBtn: 'İncele',
        retakeBtn: 'Tekrar çöz',
        openInEditorBtn: 'Aç',
        renameBtn: 'Yeniden adlandır',
        deleteBtn: 'Sil',
        accountModalTitle: 'Profil',
        accountDemoTitle: 'Demo Kullanıcı (Марко Петровски)',
        accountDemoDesc: 'Önceden tamamlanmış konular, kayıtlı testler, kompozisyonlar ve simülasyonlar.',
        switchToDemoBtn: 'Demo profili kullan',
        resetDemoBtn: 'Demo verilerini sıfırla',
        accountPersonalTitle: 'Kişisel yerel profil',
        namePlaceholder: 'Ad ve soyad',
        emailPlaceholder: 'E-posta',
        saveProfileBtn: 'Kaydet ve giriş yap',
        accountGuestTitle: 'Misafir',
        accountGuestDesc: 'İlerleme kaydı olmadan derslere, teste, kompozisyonlara ve simülasyonlara serbest erişim.',
        switchToGuestBtn: 'Misafir olarak devam et',
        closeBtn: 'Kapat'
      },
      en: {
        appName: 'Матурко',
        appTagline: 'State Matura Prep',
        guestBadge: 'Guest',
        heroTitle: 'Матурко',
        heroSubtitle: 'Calm, structured preparation for the State Matura.',
        totalMasteryLine: 'Total mastered: {done} of {total} topics across all subjects',
        heroCta: 'Start studying',
        motherTongueGroup: 'Mother Tongue',
        electiveGroup: 'Elective External Subject',
        completedTopicsText: '{done}/{total} topics',
        guestLockMsg: 'Sign in to access this section',
        signInBtn: 'Sign in',
        backToSubjects: '← All subjects',
        tabTheory: '1. THEORY',
        tabTheoryMath: '1. THEORY & PROBLEMS',
        tabTest: '2. TEST',
        tabEssay: '3. ESSAY',
        tabSimLang: '4. MATURA SIMULATION',
        tabSimMath: '3. MATURA SIMULATION',
        tabSavedLang: '5. MY SAVED',
        tabSavedMath: '4. MY SAVED',
        filterAllTopics: 'All topics',
        filterIncomplete: 'Incomplete only',
        markCompleted: 'Mark as completed',
        completedDone: 'Completed ✓',
        backToTopicList: '← Back to topics',
        backToTestReview: '← Back to review',
        testSetupTitle: 'Practice test',
        testSetupDesc: 'Questions curated from official State Matura exams (matura.gov.mk). Untimed practice mode.',
        questionCountLabel: 'Questions',
        topicSelectionLabel: 'Topics',
        allTopicsOption: 'All topics',
        customTopicsOption: 'Select specific topics',
        startTestBtn: 'Start test',
        selectAtLeastOneTopic: 'Please select at least one topic.',
        exitFocusBtn: '← Exit',
        questionOf: '{current} / {total}',
        prevQuestion: '← Previous',
        nextQuestion: 'Next →',
        finishTestBtn: 'Finish test',
        multiSelectHint: 'Select 2 correct answers',
        fillInPlaceholder: 'Your answer...',
        yourAnswer: 'Your answer',
        correctAnswer: 'Correct answer',
        unansweredLabel: 'Unanswered',
        viewDerivation: 'View derivation',
        hideDerivation: 'Hide derivation',
        testResultsTitle: 'Test results',
        scoreLabel: 'Score',
        onlyIncorrectBtn: 'Show only incorrect',
        allQuestionsBtn: 'All questions',
        noIncorrectMsg: 'No incorrect answers — great job!',
        saveTestBtn: 'Save test',
        savedSuccess: 'Saved',
        newTestBtn: 'New test',
        essayGuidelinesTitle: 'Essay guidelines',
        essayRuleWords: 'Length: 300 – 400 words.',
        essayRuleParts: '3 distinct parts (Introduction, Body, Conclusion) separated by a new line and first-line indentation (Tab or > 2 spaces).',
        essayRuleRatio: 'Proportions: Introduction ~20–30%, Body ~60–70%, Conclusion ~10–20%.',
        essayOutlinesTitle: 'Essay outline examples',
        essayEditorTitle: 'Write & check essay',
        essayTopicSelect: 'Essay prompt',
        essayTitleInputPlaceholder: 'Title for saving...',
        essayPlaceholder: '    Begin your introduction with an indented first line (press Tab)...\n    Start your body section on a new line with indentation...\n    Write your conclusion on a new line with indentation...',
        wordCountLabel: 'Words',
        partsDetectedLabel: 'Parts',
        checkEssayBtn: 'Check essay',
        saveEssayBtn: 'Save essay',
        essayFeedbackTitle: 'Essay analysis',
        essayIntro: 'Introduction',
        essayBody: 'Body',
        essayConclusion: 'Conclusion',
        essayStatusGood: 'On target',
        essayStatusWarn: 'Adjust',
        simBriefingTitle: 'Matura simulation',
        simRuleTime: 'Duration: 240 minutes (4 hours) with automatic submission.',
        simRuleContentLang: 'Full exam from official Matura past papers (matura.gov.mk) + mandatory Essay.',
        simRuleContentMath: 'Full exam from official Matura past papers (matura.gov.mk).',
        startSimBtn: 'Start simulation (240 min)',
        printTestBtn: 'Print test',
        finishSimBtn: 'Finish simulation',
        part1Test: 'Part 1: Test',
        part2Essay: 'Part 2: Essay',
        omrToggleBtn: 'OMR Sheet',
        omrGuideBtn: 'How to fill out an OMR sheet?',
        omrSheetTitle: 'OMR Sheet',
        omrOpenBoxLabel: 'Fill-in',
        saveSimBtn: 'Save simulation',
        simResultsTitle: 'Matura Simulation Results',
        dicGradeLabel: 'Grade (DIC)',
        dicPercentileLabel: 'Percentile',
        percentileSuffix: '{p}th percentile',
        submittedEssayLabel: 'Submitted essay',
        quizNavTitle: 'Quiz navigation',
        quizNavLegendCorrect: '100% correct',
        quizNavLegendPartial: 'Partially correct',
        quizNavLegendWrong: 'Incorrect',
        quizNavActiveHint: 'Click a number to jump directly',
        printModalTitle: 'Print Configuration',
        printIncludeOmr: 'Include OMR answer sheet (on a separate page)',
        printIncludeEssay: 'Include lined essay sheet (on a separate page)',
        printNowBtn: 'Print now',
        cancelBtn: 'Cancel',
        omrGuideTitle: 'How to properly fill out an OMR sheet?',
        omrGuideStep1: 'Use only a black or dark blue ballpoint pen (never pencil or marker).',
        omrGuideStep2: 'Fill in the circle containing the correct letter completely and evenly.',
        omrGuideStep3: 'Do not use checkmarks (✓), crosses (✕), dots, or partial shading.',
        omrGuideStep4: 'For open/fill-in questions, write your answer in the test booklet; graders mark points in the OMR score boxes.',
        omrCorrectLabel: 'Correct',
        omrIncorrectLabel: 'Incorrect',
        savedTestsTab: 'TEST',
        savedEssaysTab: 'ESSAY',
        savedSimTab: 'MATURA SIMULATION',
        noSavedTests: 'No saved tests for this subject yet.',
        noSavedEssays: 'No saved essays for this subject yet.',
        noSavedSims: 'No saved simulations for this subject yet.',
        reviewBtn: 'Review',
        retakeBtn: 'Retake',
        openInEditorBtn: 'Open',
        renameBtn: 'Rename',
        deleteBtn: 'Delete',
        accountModalTitle: 'Account',
        accountDemoTitle: 'Demo User (Марко Петровски)',
        accountDemoDesc: 'Pre-loaded with completed topics, saved tests, essays, and simulations.',
        switchToDemoBtn: 'Use Demo profile',
        resetDemoBtn: 'Reset demo data',
        accountPersonalTitle: 'Personal Local Profile',
        namePlaceholder: 'Full name',
        emailPlaceholder: 'Email',
        saveProfileBtn: 'Save & sign in',
        accountGuestTitle: 'Guest',
        accountGuestDesc: 'Browse lessons, tests, essays, and simulations freely without saving progress.',
        switchToGuestBtn: 'Continue as Guest',
        closeBtn: 'Close'
      }
    };

    function t(key, vars = {}) {
      const lang = state.uiLang || 'mk';
      let str = (UI_STRINGS[lang] && UI_STRINGS[lang][key]) || UI_STRINGS.mk[key] || key;
      Object.keys(vars).forEach(k => {
        str = str.replace(`{${k}}`, vars[k]);
      });
      return str;
    }

    /*************************************************************************
     * 2. CURRICULUM DATA (ONLY 5 SUBJECTS: MK, SQ, TR, EN, MATH)
     *************************************************************************/
    const SUBJECTS = [
      {
        id: 'mk',
        group: 'mother',
        isMath: false,
        targetLang: 'mk',
        bubbleLetters: ['А', 'Б', 'В', 'Г'],
        names: {
          mk: 'Македонски јазик',
          sq: 'Gjuha maqedonase',
          tr: 'Makedon Dili',
          en: 'Macedonian Language'
        },
        categories: [
          { id: 'mk_lit', names: { mk: 'Литература', sq: 'Letërsi', tr: 'Edebiyat', en: 'Literature' } },
          { id: 'mk_gram', names: { mk: 'Јазик и граматика', sq: 'Gjuhë dhe gramatikë', tr: 'Dil ve Dil Bilgisi', en: 'Language & Grammar' } },
          { id: 'mk_ortho', names: { mk: 'Правопис и изразување', sq: 'Drejtshkrim dhe shprehje', tr: 'Yazım ve Anlatım', en: 'Orthography & Expression' } }
        ]
      },
      {
        id: 'sq',
        group: 'mother',
        isMath: false,
        targetLang: 'sq',
        bubbleLetters: ['A', 'B', 'C', 'D'],
        names: {
          mk: 'Албански јазик',
          sq: 'Gjuha shqipe',
          tr: 'Arnavut Dili',
          en: 'Albanian Language'
        },
        categories: [
          { id: 'sq_lit', names: { mk: 'Албанска книжевност', sq: 'Letërsi shqipe', tr: 'Arnavut Edebiyatı', en: 'Albanian Literature' } },
          { id: 'sq_gram', names: { mk: 'Граматика и морфологија', sq: 'Gramatikë dhe morfologji', tr: 'Dil Bilgisi ve Morfoloji', en: 'Grammar & Morphology' } },
          { id: 'sq_ortho', names: { mk: 'Правопис и стил', sq: 'Drejtshkrim dhe stil', tr: 'Yazım ve Üslup', en: 'Orthography & Style' } }
        ]
      },
      {
        id: 'tr',
        group: 'mother',
        isMath: false,
        targetLang: 'tr',
        bubbleLetters: ['A', 'B', 'C', 'D'],
        names: {
          mk: 'Турски јазик',
          sq: 'Gjuha turke',
          tr: 'Türk Dili ve Edebiyatı',
          en: 'Turkish Language'
        },
        categories: [
          { id: 'tr_lit', names: { mk: 'Турска книжевност', sq: 'Letërsi turke', tr: 'Türk Edebiyatı', en: 'Turkish Literature' } },
          { id: 'tr_gram', names: { mk: 'Граматика на турски јазик', sq: 'Gramatika turke', tr: 'Dil Bilgisi', en: 'Turkish Grammar' } },
          { id: 'tr_ortho', names: { mk: 'Правопис и композиција', sq: 'Drejtshkrim dhe kompozicion', tr: 'Yazım ve Anlatım', en: 'Orthography & Composition' } }
        ]
      },
      {
        id: 'en',
        group: 'elective',
        isMath: false,
        targetLang: 'en',
        bubbleLetters: ['A', 'B', 'C', 'D'],
        names: {
          mk: 'Англиски јазик',
          sq: 'Gjuha angleze',
          tr: 'İngilizce',
          en: 'English Language'
        },
        categories: [
          { id: 'en_read', names: { mk: 'Читање и лексика', sq: 'Lexim dhe fjalor', tr: 'Okuma ve Kelime Bilgisi', en: 'Reading & Vocabulary' } },
          { id: 'en_gram', names: { mk: 'Граматика и употреба', sq: 'Gramatikë dhe përdorim', tr: 'Dil Bilgisi ve Kullanım', en: 'Grammar & Use of English' } },
          { id: 'en_write', names: { mk: 'Пишување и комуникација', sq: 'Shkrim dhe komunikim', tr: 'Yazma ve İletişim', en: 'Writing & Communication' } }
        ]
      },
      {
        id: 'math',
        group: 'elective',
        isMath: true,
        targetLang: 'dynamic',
        bubbleLetters: ['А', 'Б', 'В', 'Г'],
        names: {
          mk: 'Математика',
          sq: 'Matematikë',
          tr: 'Matematik',
          en: 'Mathematics'
        },
        categories: [
          { id: 'math_alg', names: { mk: 'Алгебра и функции', sq: 'Algjebër dhe funksione', tr: 'Cebir ve Fonksiyonlar', en: 'Algebra & Functions' } },
          { id: 'math_geo', names: { mk: 'Геометрија и тригонометрија', sq: 'Gjeometri dhe trigonometri', tr: 'Geometri ve Trigonometri', en: 'Geometry & Trigonometry' } },
          { id: 'math_calc', names: { mk: 'Комбинаторика, веројатност и анализа', sq: 'Kombinatorikë, probabilitet dhe analizë', tr: 'Kombinatorik, Olasılık ve Analiz', en: 'Combinatorics, Probability & Calculus' } }
        ]
      }
    ];

    const L = (mk, sq, tr, en) => ({ mk, sq, tr, en });

    const TOPICS = [
      // ==================== MACEDONIAN LANGUAGE ====================
      {
        id: 'mk_t1', subjectId: 'mk', categoryId: 'mk_lit',
        title: L('Романтизмот и македонската преродба', 'Romantizmi dhe rilindja maqedonase', 'Romantizm ve Makedon Uyanışı', 'Romanticism and the Macedonian Revival'),
        content: L(
          `<h4>Клучни карактеристики на романтизмот</h4>
          <p><strong>Романтизмот</strong> (крај на XVIII и прва половина на XIX век) го става во преден план <strong>чувството, фантазијата, индивидуализмот</strong> и интересот за народното творештво и историјата.</p>
          <ul>
            <li><strong>Константин Миладинов</strong> — автор на антологиската песна <em>„Т'га за југ“</em>, напишана во Москва, каде носталгијата за родниот крај (Струга и Охрид) се спротивставува на студената туѓина.</li>
            <li><strong>Григор Прличев</strong> — овенчан со ловоров венец во Атина (1860) за поемата <em>„Сердарот“</em>, во која се опева јунаштвото на Кузман Капидан и болката на мајката Неда.</li>
            <li><strong>Браќата Миладиновци</strong> — во 1861 година во Загреб го објавуваат капиталниот <em>„Зборник“</em> со народни песни.</li>
          </ul>
          <p><strong>Пример за матура:</strong> Во <em>„Сердарот“</em>, Прличев користи хомеровски стил, постојани епитети и силни компарации за да ја воздигне жртвата за заштита на народот.</p>`,
          `<h4>Karakteristikat kryesore të romantizmit</h4>
          <p><strong>Romantizmi</strong> (fundi i shek. XVIII dhe gjysma e parë e shek. XIX) vë në plan të parë <strong>ndjenjën, imagjinatën, individualizmin</strong> dhe interesimin për krijimtarinë popullore.</p>
          <ul>
            <li><strong>Konstantin Miladinov</strong> — autor i poezisë antologjike <em>"Mall për jugun" (Т'га за југ)</em>, shkruar në Moskë.</li>
            <li><strong>Grigor Prliçev</strong> — kurorëzuar me kurorë dafine në Athinë (1860) për poemën <em>"Serdari" (Сердарот)</em>.</li>
            <li><strong>Vëllezërit Miladinovci</strong> — në vitin 1861 në Zagreb botuan <em>"Përmbledhjen" (Зборник)</em> e këngëve popullore.</li>
          </ul>`,
          `<h4>Romantizmin Temel Özellikleri</h4>
          <p><strong>Romantizm</strong> (18. yüzyıl sonu ve 19. yüzyıl ilk yarısı) <strong>duyguyu, hayal gücünü, bireyselliği</strong> ve halk edebiyatına olan ilgiyi ön plana çıkarır.</p>
          <ul>
            <li><strong>Konstantin Miladinov</strong> — Moskova'da yazdığı <em>"Güney Özlemi" (Т'га за југ)</em> şiirinin yazarıdır.</li>
            <li><strong>Grigor Prliçev</strong> — 1860'ta Atina'da <em>"Serdar" (Сердарот)</em> destanıyla defne tacı kazanmıştır.</li>
            <li><strong>Miladinov Kardeşler</strong> — 1861'de Zagreb'de halk türkülerini derledikleri <em>"Zbornik"</em> eserini yayımlamışlardır.</li>
          </ul>`,
          `<h4>Key Characteristics of Romanticism</h4>
          <p><strong>Romanticism</strong> (late 18th to mid-19th century) emphasizes <strong>emotion, imagination, individualism</strong>, and deep interest in folklore and national history.</p>
          <ul>
            <li><strong>Konstantin Miladinov</strong> — author of the iconic poem <em>"Longing for the South" (Т'га за југ)</em>, written in Moscow contrasting cold exile with warm Struga and Ohrid.</li>
            <li><strong>Grigor Prlichev</strong> — crowned with a laurel wreath in Athens (1860) for his epic poem <em>"The Sirdar" (Сердарот)</em>.</li>
            <li><strong>The Miladinov Brothers</strong> — published their landmark <em>Anthology of Folk Songs (Зборник)</em> in Zagreb in 1861.</li>
          </ul>`
        )
      },
      {
        id: 'mk_t2', subjectId: 'mk', categoryId: 'mk_lit',
        title: L('Реализмот и модернизмот во светската книжевност', 'Realizmi dhe modernizmi në letërsinë botërore', 'Dünya Edebiyatında Realizm ve Modernizm', 'Realism and Modernism in World Literature'),
        content: L(
          `<h4>Од објективна стварност до внатрешен монолог</h4>
          <ul>
            <li><strong>Реализам:</strong> Објективно прикажување на општеството, типични ликови во типични околности. Претставници: <em>Оноре де Балзак</em> („Чичко Горио“ — темата за родителската слепа љубов и моќта на парите) и <em>Фјодор М. Достоевски</em> („Злосторство и казна“ — психолошки реализам и теоријата на Раскољников за „необичните луѓе“).</li>
            <li><strong>Модернизам (XX век):</strong> Отуѓеност на современиот човек, апсурд, тек на свеста. Претставници: <em>Франц Кафка</em> („Процес“, „Преобразба“), <em>Албер Ками</em> („Странецот“ — филозофија на апсурдот и ликот на Мерсо).</li>
          </ul>`,
          `<h4>Nga realiteti objektiv te monologu i brendshëm</h4>
          <ul>
            <li><strong>Realizmi:</strong> Pasqyrim objektiv i shoqërisë. Përfaqësues: <em>Honore de Balzak</em> ("Xhaxhai Gorio") dhe <em>Fjodor Dostojevski</em> ("Krim dhe ndëshkim").</li>
            <li><strong>Modernizmi (shek. XX):</strong> Tjetërsimi i njeriut bashkëkohor, absurdi, rrjedha e vetëdijes: <em>Franc Kafka</em> ("Procesi", "Metamorfoza"), <em>Alber Kamy</em> ("I huaji").</li>
          </ul>`,
          `<h4>Nesnel Gerçeklikten İç Monoloğa</h4>
          <ul>
            <li><strong>Realizm:</strong> Toplumun nesnel yansıması. Temsilcileri: <em>Honoré de Balzac</em> ("Goriot Baba") ve <em>Fyodor Dostoyevski</em> ("Suç ve Ceza").</li>
            <li><strong>Modernizm (20. yy):</strong> Modern insanın yabancılaşması ve absürtlük: <em>Franz Kafka</em> ("Dava", "Dönüşüm"), <em>Albert Camus</em> ("Yabancı").</li>
          </ul>`,
          `<h4>From Objective Reality to Interior Monologue</h4>
          <ul>
            <li><strong>Realism:</strong> Objective depiction of society and typical characters. Key works: <em>Honoré de Balzac's</em> "Père Goriot" and <em>Fyodor Dostoevsky's</em> "Crime and Punishment".</li>
            <li><strong>Modernism (20th Century):</strong> Alienation, absurdity, and stream of consciousness: <em>Franz Kafka</em> ("The Trial", "The Metamorphosis") and <em>Albert Camus</em> ("The Stranger").</li>
          </ul>`
        )
      },
      {
        id: 'mk_t3', subjectId: 'mk', categoryId: 'mk_lit',
        title: L('Современа македонска поезија и проза', 'Poezia dhe proza bashkëkohore maqedonase', 'Çağdaş Makedon Şiiri ve Nesri', 'Contemporary Macedonian Poetry and Prose'),
        content: L(
          `<h4>Темелите на современата македонска литература</h4>
          <ul>
            <li><strong>Кочо Рацин</strong> — стихозбирката <em>„Бели мугри“</em> (Самобор, 1939), врв на социјалната поезија („Денови“, „Ленка“, „Тутуноберачите“).</li>
            <li><strong>Блаже Конески</strong> — поет („Везилка“, „Тешкото“), прозаист и кодификатор на македонскиот стандарден јазик.</li>
            <li><strong>Ацо Шопов</strong> — интимна и медитативна лирика („Очи“, „Небиднина“).</li>
            <li><strong>Петре М. Андреевски</strong> — романот <em>„Пиреј“</em> (1980), судбината на Јон и Велика како симбол на непокорот на македонскиот народ.</li>
          </ul>`,
          `<h4>Themelet e letërsisë bashkëkohore maqedonase</h4>
          <ul>
            <li><strong>Koço Racin</strong> — përmbledhja <em>"Agimet e bardha" (Бели мугри, 1939)</em>, kulmi i poezisë sociale.</li>
            <li><strong>Bllazhe Koneski</strong> — poet ("Qëndistarja", "E rënda") dhe kodifikues i gjuhës standarde maqedonase.</li>
            <li><strong>Petre M. Andreevski</strong> — romani <em>"Pirej" (1980)</em>, fati i Jonit dhe Velikës.</li>
          </ul>`,
          `<h4>Çağdaş Makedon Edebiyatının Temelleri</h4>
          <ul>
            <li><strong>Koço Racin</strong> — toplumsal şiirin zirvesi olan <em>"Beyaz Şafaklar" (Бели мугри, 1939)</em> şiir kitabı.</li>
            <li><strong>Blaje Koneski</strong> — şair ve standart Makedon dilinin düzenleyicisi.</li>
            <li><strong>Petre M. Andreevski</strong> — <em>"Pirey" (1980)</em> romanı, Yon ve Velika'nın direniş öyküsü.</li>
          </ul>`,
          `<h4>Foundations of Contemporary Macedonian Literature</h4>
          <ul>
            <li><strong>Kočo Racin</strong> — <em>"White Dawns" (Бели мугри, 1939)</em>, pinnacle of social poetry ("Days", "Lenka").</li>
            <li><strong>Blaže Koneski</strong> — poet ("The Embroideress", "Teškoto") and codifier of standard Macedonian.</li>
            <li><strong>Petre M. Andreevski</strong> — the novel <em>"Pirej" (1980)</em>, depicting resilience through Jon and Velika.</li>
          </ul>`
        )
      },
      {
        id: 'mk_t4', subjectId: 'mk', categoryId: 'mk_gram',
        title: L('Глаголски времиња и начини', 'Kohët dhe mënyrat e foljes', 'Fiil Zamanları ve Kipleri', 'Verb Tenses and Moods'),
        content: L(
          `<h4>Систем на глаголски форми во македонскиот јазик</h4>
          <ul>
            <li><strong>Минато определено свршено време (аорист):</strong> Дејство завршено во минатото пред моментот на зборувањето (<em>прочитав, дојдоа</em>).</li>
            <li><strong>Минато определено несвршено време (имперфект):</strong> Дејство што траело во одреден минат момент (<em>читав, доаѓаа</em>).</li>
            <li><strong>Минато неопределено време (перфект):</strong> Се образува со <em>сум</em> + глаголска л-форма (<em>сум читал, дошле</em>).</li>
            <li><strong>Заповеден начин (императив):</strong> Изразува наредба или молба (<em>Читај! Дојдете!</em>).</li>
            <li><strong>Можен начин (потенцијал):</strong> Честичката <em>би</em> + глаголска л-форма (<em>би читал, би дошле</em>).</li>
          </ul>`,
          `<h4>Sistemi i formave foljore në gjuhën maqedonase</h4>
          <ul>
            <li><strong>Aoristi (минато определено свршено):</strong> Veprim i përfunduar në të shkuarën (<em>прочитав, дојдоа</em>).</li>
            <li><strong>Imperfekti (минато определено несвршено):</strong> Veprim i zgjatur në të shkuarën (<em>читав, доаѓаа</em>).</li>
            <li><strong>Potenciali (можен начин):</strong> Pjesëza <em>би</em> + forma me -л (<em>би читал</em>).</li>
          </ul>`,
          `<h4>Makedonca Fiil Çekimleri ve Kipleri</h4>
          <ul>
            <li><strong>Aorist (Belirli geçmiş bitmiş):</strong> Geçmişte tamamlanmış eylem (<em>прочитав, дојдоа</em>).</li>
            <li><strong>İmperfekt (Belirli geçmiş süregelen):</strong> Geçmişte devam eden eylem (<em>читав, доаѓаа</em>).</li>
            <li><strong>Potansiyel (Dilek/Şart kipi):</strong> <em>би</em> edatı + -л ortacı (<em>би читал</em>).</li>
          </ul>`,
          `<h4>System of Verb Forms in Macedonian</h4>
          <ul>
            <li><strong>Aorist (Past Definite Complete):</strong> Completed action witnessed or known directly (<em>прочитав, дојдоа</em>).</li>
            <li><strong>Imperfect (Past Definite Incomplete):</strong> Ongoing past action (<em>читав, доаѓаа</em>).</li>
            <li><strong>Perfect (Past Indefinite):</strong> Formed with <em>сум</em> + verbal l-form (<em>сум читал, дошле</em>).</li>
            <li><strong>Conditional Mood:</strong> Particle <em>би</em> + verbal l-form (<em>би читал</em>).</li>
          </ul>`
        )
      },
      {
        id: 'mk_t5', subjectId: 'mk', categoryId: 'mk_gram',
        title: L('Сложени реченици (напоредни и зависносложени)', 'Fjalitë e përbëra (të bashkërenditura dhe të nënrenditura)', 'Birleşik Cümleler (Sıralı ve Yan Cümleler)', 'Compound and Complex Sentences'),
        content: L(
          `<h4>Видови сложени реченици</h4>
          <p><strong>1. Независносложени (напоредни) реченици:</strong></p>
          <ul>
            <li><strong>Составни:</strong> сврзници <em>и, па, та, ни, ниту</em>.</li>
            <li><strong>Спротивни:</strong> сврзници <em>а, но, ама, туку, меѓутоа</em> (секогаш се одвојуваат со запирка!).</li>
            <li><strong>Разделни:</strong> сврзници <em>или, или-или, де-де</em>.</li>
          </ul>
          <p><strong>2. Зависносложени реченици:</strong></p>
          <ul>
            <li><strong>Временски:</strong> <em>кога, откако, штом, додека</em>.</li>
            <li><strong>Причински:</strong> <em>бидејќи, затоа што, зашто</em>.</li>
            <li><strong>Условни:</strong> <em>ако, да, доколку</em>.</li>
            <li><strong>Односни:</strong> <em>кој, што, чиј</em>.</li>
          </ul>`,
          `<h4>Llojet e fjalive të përbëra</h4>
          <ul>
            <li><strong>Të bashkërenditura kundërshtore:</strong> lidhëzat <em>а, но, ама, туку, меѓутоа</em> (ndërmjet tyre vihet gjithmonë presje).</li>
            <li><strong>Të nënrenditura:</strong> kohore (<em>кога, штом</em>), shkakore (<em>бидејќи, затоа што</em>), kushtore (<em>ако, доколку</em>).</li>
          </ul>`,
          `<h4>Birleşik Cümle Türleri</h4>
          <ul>
            <li><strong>Karşıtlık bağlaçlı cümleler:</strong> <em>а, но, ама, туку, меѓутоа</em> (önlerine her zaman virgül konur).</li>
            <li><strong>Yan cümleler:</strong> zaman (<em>кога, штом</em>), neden (<em>бидејќи, затоа што</em>), koşul (<em>ако, доколку</em>).</li>
          </ul>`,
          `<h4>Types of Compound and Complex Sentences</h4>
          <ul>
            <li><strong>Coordinated Adversative Clauses:</strong> Conjunctions <em>а, но, ама, туку, меѓутоа</em> (always preceded by a comma).</li>
            <li><strong>Subordinate Clauses:</strong> Temporal (<em>кога, штом</em>), Causal (<em>бидејќи, затоа што</em>), Conditional (<em>ако, доколку</em>), Relative (<em>кој, што, чиј</em>).</li>
          </ul>`
        )
      },
      {
        id: 'mk_t6', subjectId: 'mk', categoryId: 'mk_ortho',
        title: L('Правописни правила: голема буква, слеано и разделено пишување', 'Rregullat drejtshkrimore: shkronja e madhe, shkrimi bashkë dhe ndaras', 'Yazım Kuralları: Büyük Harf, Bitişik ve Ayrı Yazım', 'Orthography Rules: Capitalization, Joined and Separate Spelling'),
        content: L(
          `<h4>Најчести матурски правописни стапици</h4>
          <ul>
            <li><strong>Одречна честичка НЕ:</strong> Со глаголи се пишува <strong>разделено</strong> (<em>не знам, не можам, не сакам</em>), освен кај <em>немам, нејќам, немој</em>. Со именки и придавки се пишува <strong>слеано</strong> (<em>непријател, невозможен</em>).</li>
            <li><strong>Голема буква:</strong> Имиња на празници — само првиот збор со голема буква (<em>Нова година, Први мај, Осми септември</em>). Присвојни придавки на <em>-ов, -ев, -ин</em> се пишуваат со голема буква (<em>Марков, Петров</em>), а на <em>-ски, -шки, -чки</em> со мала буква (<em>македонски, скопски</em>).</li>
            <li><strong>Броеви:</strong> Броевите до сто се пишуваат слеано само до дваесет (<em>единаесет, деветнаесет</em>), а потоа разделено (<em>дваесет и пет, сто четириесет и два</em>).</li>
          </ul>`,
          `<h4>Grackat më të shpeshta drejtshkrimore</h4>
          <ul>
            <li><strong>Pjesëza mohuese НЕ:</strong> Me folje shkruhet <strong>ndaras</strong> (<em>не знам, не можам</em>), përveç <em>немам, нејќам, немој</em>.</li>
            <li><strong>Shkronja e madhe:</strong> Festat shkruhen me shkronjë të madhe vetëm në fjalën e parë (<em>Нова година, Осми септември</em>). Mbiemrat me <em>-ски</em> shkruhen me të vogël (<em>македонски, скопски</em>).</li>
          </ul>`,
          `<h4>En Sık Sorulan Yazım Kuralları</h4>
          <ul>
            <li><strong>Olumsuzluk edatı НЕ:</strong> Fiillerle <strong>ayrı</strong> yazılır (<em>не знам, не можам</em>); istisnalar: <em>немам, нејќам, немој</em>.</li>
            <li><strong>Büyük harf:</strong> Bayram adlarında sadece ilk kelime büyük yazılır (<em>Нова година, Осми септември</em>). <em>-ски</em> eki alan sıfatlar küçük yazılır (<em>македонски</em>).</li>
          </ul>`,
          `<h4>Most Common Matura Orthography Traps</h4>
          <ul>
            <li><strong>Negative particle НЕ:</strong> Written <strong>separately</strong> before verbs (<em>не знам, не можам</em>), except <em>немам, нејќам, немој</em>. Written <strong>together</strong> with nouns/adjectives (<em>непријател, невозможен</em>).</li>
            <li><strong>Capitalization:</strong> Holidays capitalize only the first word (<em>Нова година, Осми септември</em>). Adjectives ending in <em>-ски</em> use lowercase (<em>македонски, скопски</em>).</li>
          </ul>`
        )
      },

      // ==================== ALBANIAN LANGUAGE ====================
      {
        id: 'sq_t1', subjectId: 'sq', categoryId: 'sq_lit',
        title: L('Албанската ренесанса: Наим Фрашери и Ѓерѓ Фишта', 'Rilindja Kombëtare: Naim Frashëri dhe Gjergj Fishta', 'Arnavut Ulusal Uyanışı: Naim Fraşeri ve Gjergj Fishta', 'Albanian National Renaissance: Naim Frashëri & Gjergj Fishta'),
        content: L(
          `<h4>Главни белези на Националната преродба</h4>
          <ul>
            <li><strong>Наим Фрашери</strong> — „апостолот на албанството“, автор на пасторалната поема <em>„Bagëti e Bujqësi“</em> и историскиот еп <em>„Istori' e Skënderbeut“</em>.</li>
            <li><strong>Ѓерѓ Фишта</strong> — автор на епското дело <em>„Lahuta e Malcís“</em>.</li>
          </ul>`,
          `<h4>Veçoritë kryesore të Rilindjes Kombëtare Shqiptare</h4>
          <p><strong>Rilindja Kombëtare</strong> (shek. XIX) u udhëhoq nga ideali i lirisë, gjuhës dhe identitetit kombëtar.</p>
          <ul>
            <li><strong>Naim Frashëri</strong> — poeti kombëtar i Rilindjes; autor i poemës lirike-pastorale <em>"Bagëti e Bujqësi"</em> (1886) dhe poemës epike <em>"Istori' e Skënderbeut"</em>.</li>
            <li><strong>Gjergj Fishta</strong> — autor i kryeveprës epike <em>"Lahuta e Malcís"</em> (30 këngë), e shkruar në dialektin gegë me vargun tetërrokësh popullor.</li>
            <li><strong>Jeronim de Rada</strong> — përfaqësues i letërsisë arbëreshe me poemën <em>"Këngët e Milosaos"</em>.</li>
          </ul>`,
          `<h4>Arnavut Ulusal Uyanışının Temel Özellikleri</h4>
          <ul>
            <li><strong>Naim Fraşeri</strong> — Ulusal Uyanışın ulusal şairi; <em>"Bagëti e Bujqësi"</em> ve <em>"Istori' e Skënderbeut"</em> eserlerinin yazarıdır.</li>
            <li><strong>Gjergj Fishta</strong> — 30 bölümlük epik başyapıt <em>"Lahuta e Malcís"</em> eserinin yazarıdır.</li>
          </ul>`,
          `<h4>Key Features of the Albanian National Renaissance</h4>
          <ul>
            <li><strong>Naim Frashëri</strong> — National Poet of the Renaissance; author of <em>"Bagëti e Bujqësi"</em> (1886) and <em>"Istori' e Skënderbeut"</em>.</li>
            <li><strong>Gjergj Fishta</strong> — author of the epic masterpiece <em>"Lahuta e Malcís"</em> (30 cantos), written in the Gheg dialect.</li>
            <li><strong>Jeronim de Rada</strong> — Arbëreshë romantic poet, author of <em>"Songs of Milosao"</em>.</li>
          </ul>`
        )
      },
      {
        id: 'sq_t2', subjectId: 'sq', categoryId: 'sq_lit',
        title: L('Современа албанска книжевност: Исмаил Кадаре и Миѓени', 'Letërsia moderne shqipe: Migjeni dhe Ismail Kadare', 'Modern Arnavut Edebiyatı: Migjeni ve İsmail Kadare', 'Modern Albanian Literature: Migjeni & Ismail Kadare'),
        content: L(
          `<h4>Премин кон модернизам и светска слава</h4>
          <ul>
            <li><strong>Миѓени</strong> — збирката <em>„Vargjet e lira“</em>, социјален бунт и критика на сиромаштијата.</li>
            <li><strong>Исмаил Кадаре</strong> — <em>„Gjenerali i ushtrisë së vdekur“</em>, <em>„Kështjella“</em>, <em>„Pallati i ëndrrave“</em>.</li>
          </ul>`,
          `<h4>Kthesa drejt modernes dhe romani bashkëkohor</h4>
          <ul>
            <li><strong>Migjeni (Millosh Gjergj Nikolla)</strong> — përmbledhja <em>"Vargjet e lira"</em> (1936), solli frymën moderne, revoltën sociale dhe vargun e lirë në poezinë shqipe.</li>
            <li><strong>Lasgush Poradeci</strong> — poeti i lirikës filozofike dhe dashurore (<em>"Vallja e yjeve"</em>, <em>"Ylli i zemrës"</em>).</li>
            <li><strong>Ismail Kadare</strong> — prozatori më i njohur shqiptar në botë: <em>"Gjenerali i ushtrisë së vdekur"</em>, <em>"Kështjella"</em>, <em>"Pallati i ëndrrave"</em>.</li>
          </ul>`,
          `<h4>Modernizme Geçiş ve Çağdaş Roman</h4>
          <ul>
            <li><strong>Migjeni</strong> — <em>"Vargjet e lira"</em> (1936) ile Arnavut şiirine toplumsal eleştiri ve serbest nazmı getirdi.</li>
            <li><strong>İsmail Kadare</strong> — Dünyaca ünlü Arnavut romancı: <em>"Ölü Ordunun Generali"</em>, <em>"Kale"</em>, <em>"Düşler Sarayı"</em>.</li>
          </ul>`,
          `<h4>Transition to Modernism and Contemporary Fiction</h4>
          <ul>
            <li><strong>Migjeni</strong> — his collection <em>"Free Verses" (Vargjet e lira, 1936)</em> introduced social revolt and free verse.</li>
            <li><strong>Lasgush Poradeci</strong> — master of philosophical and lyrical poetry (<em>"Dance of the Stars"</em>).</li>
            <li><strong>Ismail Kadare</strong> — globally acclaimed novelist: <em>"The General of the Dead Army"</em>, <em>"The Siege"</em>, <em>"The Palace of Dreams"</em>.</li>
          </ul>`
        )
      },
      {
        id: 'sq_t3', subjectId: 'sq', categoryId: 'sq_lit',
        title: L('Литературни родови и стилски фигури', 'Gjinitë letrare dhe figurat stilistike', 'Edebi Türler ve Söz Sanatları', 'Literary Genres and Figures of Speech'),
        content: L(
          `<h4>Стилски фигури на матурскиот испит</h4>
          <ul>
            <li><strong>Метафора, компарација, персонификација, хипербола, антитеза, алегорија.</strong></li>
          </ul>`,
          `<h4>Gjinitë letrare dhe figurat stilistike kryesore</h4>
          <ul>
            <li><strong>Tri gjinitë letrare:</strong> Lirika (shpreh ndjenjat e brendshme), Epika (rrëfen ngjarje në prozë ose vargje), Dramatika (veprim skenik përmes dialogut).</li>
            <li><strong>Figurat stilistike:</strong> <em>Metafora</em> (krahasim i shkurtuar), <em>Krahasimi</em> (me fjalët <em>si, porsi, ashtu si</em>), <em>Personifikimi</em> (veshja e sendeve me tipare njerëzore), <em>Antiteza</em> (vënia përballë e koncepteve të kundërta).</li>
          </ul>`,
          `<h4>Edebi Türler ve Başlıca Söz Sanatları</h4>
          <ul>
            <li><strong>Üç edebi tür:</strong> Lirik, Epik, Dramatik.</li>
            <li><strong>Söz sanatları:</strong> <em>Metafora</em> (istiare), <em>Krahasimi</em> (benzetme), <em>Personifikimi</em> (kişileştirme), <em>Antiteza</em> (tezat).</li>
          </ul>`,
          `<h4>Literary Genres and Key Figures of Speech</h4>
          <ul>
            <li><strong>Three Literary Genres:</strong> Lyric, Epic, and Dramatic.</li>
            <li><strong>Figures of Speech:</strong> <em>Metaphor</em>, <em>Simile</em> (using <em>si, porsi</em>), <em>Personification</em>, and <em>Antithesis</em>.</li>
          </ul>`
        )
      },
      {
        id: 'sq_t4', subjectId: 'sq', categoryId: 'sq_gram',
        title: L('Падежи и членување на именките', 'Rasat dhe shquarsia e emrave', 'İsimlerin Halleri ve Belirlilik Ekleri', 'Noun Cases and Definiteness'),
        content: L(
          `<h4>Пет падежи во албанскиот јазик</h4>
          <ul>
            <li><strong>Emërore, Gjinore, Dhanore, Kallëzore, Rrjedhore.</strong></li>
          </ul>`,
          `<h4>Pesë rasat e emrit në gjuhën shqipe</h4>
          <p>Emri në gjuhën shqipe lakohet në dy trajta (<strong>e pashquar</strong> dhe <strong>e shquar</strong>) dhe në <strong>5 rasa</strong>:</p>
          <ul>
            <li><strong>Emërore (Nominativ):</strong> Kush? Cili? (<em>një libër / libri</em>)</li>
            <li><strong>Gjinore (Gjenitiv):</strong> I/e kujt? (gjithmonë me nyjën e përparme <em>i, e, të, së</em>: <em>i librit</em>)</li>
            <li><strong>Dhanore (Dativ):</strong> Kujt? (<em>librit</em>)</li>
            <li><strong>Kallëzore (Akuzativ):</strong> Kë? Cilin? (<em>një libër / librin</em>)</li>
            <li><strong>Rrjedhore (Ablativ):</strong> Prej kujt? Nga cili? (<em>prej librit</em>)</li>
          </ul>`,
          `<h4>Arnavutçada İsimlerin Beş Hali</h4>
          <ul>
            <li><strong>Emërore (Yalın hal):</strong> <em>një libër / libri</em></li>
            <li><strong>Gjinore (Tamlayan hali):</strong> <em>i librit</em></li>
            <li><strong>Dhanore (Yönelme hali):</strong> <em>librit</em></li>
            <li><strong>Kallëzore (Belirtme hali):</strong> <em>një libër / librin</em></li>
            <li><strong>Rrjedhore (Ayrılma hali):</strong> <em>prej librit</em></li>
          </ul>`,
          `<h4>The Five Noun Cases in Albanian</h4>
          <ul>
            <li><strong>Nominative (Emërore):</strong> <em>një libër / libri</em></li>
            <li><strong>Genitive (Gjinore):</strong> <em>i librit</em></li>
            <li><strong>Dative (Dhanore):</strong> <em>librit</em></li>
            <li><strong>Accusative (Kallëzore):</strong> <em>një libër / librin</em></li>
            <li><strong>Ablative (Rrjedhore):</strong> <em>prej librit</em></li>
          </ul>`
        )
      },
      {
        id: 'sq_t5', subjectId: 'sq', categoryId: 'sq_gram',
        title: L('Начини на глаголот (Dëftore, Lidhore, Kushtore, Habitore)', 'Mënyrat e foljes në gjuhën shqipe', 'Arnavutçada Fiil Kipleri', 'Verb Moods in Albanian'),
        content: L(
          `<h4>Шест глаголски начини</h4>
          <ul>
            <li><strong>Dëftore, Lidhore, Kushtore, Habitore, Dëshirore, Urdhërore.</strong></li>
          </ul>`,
          `<h4>Gjashtë mënyrat e foljes</h4>
          <ul>
            <li><strong>Mënyra dëftore:</strong> Paraqet veprimin si real (<em>shkruaj, shkrova, kam shkruar</em>).</li>
            <li><strong>Mënyra lidhore:</strong> Formohet me pjesëzën <em>të</em> (<em>të shkruaj, të lexosh</em>).</li>
            <li><strong>Mënyra kushtore:</strong> Formohet me <em>do të</em> + e pakryera e lidhores (<em>do të shkruaja</em>).</li>
            <li><strong>Mënyra habitore:</strong> Shpreh habi ose befasi (<em>shkruakam, paskam shkruar</em>).</li>
            <li><strong>Mënyra dëshirore:</strong> Shpreh urim ose mallkim (<em>rrofsh, shkrofsha</em>).</li>
            <li><strong>Mënyra urdhërore:</strong> Shpreh urdhër ose lutje (<em>shkruaj!, shkruani!</em>).</li>
          </ul>`,
          `<h4>Altı Fiil Kipi</h4>
          <ul>
            <li><strong>Dëftore:</strong> <em>shkruaj, shkrova</em></li>
            <li><strong>Lidhore:</strong> <em>të shkruaj</em></li>
            <li><strong>Kushtore:</strong> <em>do të shkruaja</em></li>
            <li><strong>Habitore:</strong> <em>shkruakam</em></li>
            <li><strong>Dëshirore:</strong> <em>rrofsh</em></li>
            <li><strong>Urdhërore:</strong> <em>shkruaj!</em></li>
          </ul>`,
          `<h4>Six Verb Moods in Albanian</h4>
          <ul>
            <li><strong>Indicative (Dëftore):</strong> Real action (<em>shkruaj, shkrova</em>).</li>
            <li><strong>Subjunctive (Lidhore):</strong> Formed with particle <em>të</em> (<em>të shkruaj</em>).</li>
            <li><strong>Conditional (Kushtore):</strong> <em>do të</em> + imperfect subjunctive (<em>do të shkruaja</em>).</li>
            <li><strong>Admirative (Habitore):</strong> Expresses surprise (<em>shkruakam</em>).</li>
            <li><strong>Optative (Dëshirore):</strong> Wishes/blessings (<em>rrofsh</em>).</li>
            <li><strong>Imperative (Urdhërore):</strong> Commands (<em>shkruaj!</em>).</li>
          </ul>`
        )
      },
      {
        id: 'sq_t6', subjectId: 'sq', categoryId: 'sq_ortho',
        title: L('Правопис на самогласката ë и одречните честички', 'Drejtshkrimi i zanores ë dhe i pjesëzave mohuese', 'ë Ünlüsünün ve Olumsuzluk Edatlarının Yazımı', 'Orthography of Vowel ë and Negative Particles'),
        content: L(
          `<h4>Правописни правила од Конгресот на правописот (1972)</h4>
          <ul>
            <li><strong>Ненагласено ë на крајот од зборот, предложни изрази и честичката nuk / s'.</strong></li>
          </ul>`,
          `<h4>Rregulla themelore të drejtshkrimit</h4>
          <ul>
            <li><strong>Zanorja ë e patheksuar fundore:</strong> Shkruhet te emrat femërorë në trajtën e pashquar (<em>fushë, punë</em>) dhe te mbiemrat e nyjshëm (<em>i mirë, e bukur</em>).</li>
            <li><strong>Pjesëzat mohuese nuk dhe s':</strong> Pjesëza <em>nuk</em> shkruhet gjithmonë ndaras nga folja (<em>nuk di, nuk shkoj</em>), ndërsa <em>s'</em> shkruhet me apostrof dhe ngjitur me foljen (<em>s'di, s'shkoj</em>).</li>
            <li><strong>Shkronja e madhe:</strong> Emrat e popujve dhe mbiemrat e prejardhur prej tyre shkruhen me shkronjë të vogël (<em>shqiptar, gjuha shqipe, qyteti i Shkupit</em>).</li>
          </ul>`,
          `<h4>Temel Yazım Kuralları</h4>
          <ul>
            <li><strong>Olumsuzluk edatları nuk ve s':</strong> <em>nuk</em> fiilden ayrı yazılır (<em>nuk di</em>), <em>s'</em> ise kesme işaretiyle bitişik yazılır (<em>s'di</em>).</li>
            <li><strong>Büyük harf:</strong> Millet adları ve bunlardan türeyen sıfatlar küçük harfle yazılır (<em>shqiptar, gjuha shqipe</em>).</li>
          </ul>`,
          `<h4>Core Albanian Orthography Rules</h4>
          <ul>
            <li><strong>Negative particles nuk and s':</strong> <em>nuk</em> is written separately before verbs (<em>nuk di</em>), while <em>s'</em> is attached with an apostrophe (<em>s'di</em>).</li>
            <li><strong>Capitalization:</strong> Demonyms and language adjectives are written in lowercase (<em>shqiptar, gjuha shqipe</em>).</li>
          </ul>`
        )
      },

      // ==================== TURKISH LANGUAGE ====================
      {
        id: 'tr_t1', subjectId: 'tr', categoryId: 'tr_lit',
        title: L('Танзимат и Сервет-и Фунун книжевност', 'Letërsia e Tanzimatit dhe Servet-i Fünun', 'Tanzimat ve Servet-i Fünun Edebiyatı', 'Tanzimat and Servet-i Fünun Literature'),
        content: L(
          `<h4>Модернизација на турската книжевност во XIX век</h4>
          <ul>
            <li><strong>Танзимат (1860):</strong> Шинаси, Намик Кемал („Vatan yahut Silistre“), Зија Паша.</li>
            <li><strong>Сервет-и Фунун (1896–1901):</strong> Тевфик Фикрет, Халит Зија Ушаклигил („Aşk-ı Memnu“).</li>
          </ul>`,
          `<h4>Modernizimi i letërsisë turke në shek. XIX</h4>
          <ul>
            <li><strong>Tanzimat (1860):</strong> Ibrahim Shinasi, Namik Kemal ("Vatan yahut Silistre"), Ziya Pasha.</li>
            <li><strong>Servet-i Fünun (1896–1901):</strong> Tevfik Fikret, Halit Ziya Ushakligil ("Aşk-ı Memnu").</li>
          </ul>`,
          `<h4>Batı Etkisinde Gelişen Türk Edebiyatı</h4>
          <ul>
            <li><strong>Tanzimat Dönemi (1860):</strong> <em>İbrahim Şinasi</em> ilk özel gazete Tercüman-ı Ahval'i ve ilk yerli tiyatro eseri <em>"Şair Evlenmesi"</em>ni yazmıştır. <em>Namık Kemal</em> "Vatan Şairi" olarak bilinir (<em>"Vatan yahut Silistre"</em>, <em>"İntibah"</em>).</li>
            <li><strong>Servet-i Fünun Dönemi (1896–1901):</strong> "Sanat için sanat" anlayışı benimsenmiştir. <em>Tevfik Fikret</em> şiirde, <em>Halit Ziya Uşaklıgil</em> ise Batılı anlamda ilk modern romanlar olan <em>"Mai ve Siyah"</em> ile <em>"Aşk-ı Memnu"</em> ile öne çıkar.</li>
          </ul>`,
          `<h4>Modernization of Turkish Literature in the 19th Century</h4>
          <ul>
            <li><strong>Tanzimat Period (1860):</strong> <em>İbrahim Şinasi</em> wrote the first domestic play <em>"Şair Evlenmesi"</em>; <em>Namık Kemal</em> authored <em>"Vatan yahut Silistre"</em>.</li>
            <li><strong>Servet-i Fünun (1896–1901):</strong> <em>Tevfik Fikret</em> in poetry and <em>Halit Ziya Uşaklıgil</em> with modern novels <em>"Mai ve Siyah"</em> and <em>"Aşk-ı Memnu"</em>.</li>
          </ul>`
        )
      },
      {
        id: 'tr_t2', subjectId: 'tr', categoryId: 'tr_lit',
        title: L('Национална книжевност и републикански период', 'Letërsia Kombëtare dhe Periudha Republikane', 'Millî Edebiyat ve Cumhuriyet Dönemi', 'National Literature and Republican Era'),
        content: L(
          `<h4>Јазично поедноставување и современа проза</h4>
          <ul>
            <li><strong>Национална книжевност:</strong> Омер Сејфетин, Зија Ѓокалп, Халиде Едип Адивар, Решат Нури Ѓунтекин („Çalıkuşu“).</li>
            <li><strong>Републикански период:</strong> Јахја Кемал Бејатли, Орхан Вели Каник (Гарип), Јашар Кемал („İnce Memed“).</li>
          </ul>`,
          `<h4>Thjeshtimi gjuhësor dhe proza bashkëkohore</h4>
          <ul>
            <li><strong>Letërsia Kombëtare:</strong> Ömer Seyfettin, Halide Edip Adıvar, Reşat Nuri Güntekin ("Çalıkuşu").</li>
            <li><strong>Periudha Republikane:</strong> Orhan Veli Kanık (Garip), Yaşar Kemal ("İnce Memed").</li>
          </ul>`,
          `<h4>Yeni Lisan Hareketi ve Cumhuriyet Dönemi</h4>
          <ul>
            <li><strong>Millî Edebiyat (1911–1923):</strong> Selanik'te çıkan <em>Genç Kalemler</em> dergisinde Ömer Seyfettin ve Ziya Gökalp "Yeni Lisan" makalesiyle sade Türkçeyi savunmuştur. <em>Reşat Nuri Güntekin</em> (<em>"Çalıkuşu"</em>), <em>Halide Edip Adıvar</em> (<em>"Ateşten Gömlek"</em>) dönemin önemli romancılarıdır.</li>
            <li><strong>Cumhuriyet Dönemi:</strong> <em>Orhan Veli Kanık</em> öncülüğündeki <strong>Garip Akımı (I. Yeni)</strong> ölçü ve uyağı reddederek sokağın dilini şiire taşımıştır. Toplumcu gerçekçi romanda <em>Yaşar Kemal</em> (<em>"İnce Memed"</em>) öne çıkar.</li>
          </ul>`,
          `<h4>Language Simplification and Republican Era</h4>
          <ul>
            <li><strong>National Literature (1911–1923):</strong> Ömer Seyfettin's "Yeni Lisan" movement, Reşat Nuri Güntekin (<em>"Çalıkuşu"</em>), Halide Edip Adıvar.</li>
            <li><strong>Republican Era:</strong> Orhan Veli Kanık's <em>Garip</em> poetic movement and Yaşar Kemal's novel <em>"İnce Memed"</em>.</li>
          </ul>`
        )
      },
      {
        id: 'tr_t3', subjectId: 'tr', categoryId: 'tr_lit',
        title: L('Балканска турска книжевност во Македонија', 'Letërsia turke në Maqedoni', 'Makedonya’da Türk Edebiyatı', 'Turkish Literature in North Macedonia'),
        content: L(
          `<h4>Истакнати автори од Скопје и Македонија</h4>
          <ul>
            <li><strong>Неџати Зекерија, Илхами Емин, Фахри Каја, Суат Енѓулу.</strong></li>
          </ul>`,
          `<h4>Autorë të shquar turq në Maqedoni</h4>
          <ul>
            <li><strong>Necati Zekeriya, İlhami Emin, Fahri Kaya, Suat Engüllü.</strong></li>
          </ul>`,
          `<h4>Makedonya Türk Edebiyatının Öncüleri</h4>
          <ul>
            <li><strong>Necati Zekeriya:</strong> Çocuk edebiyatı ve öyküleriyle tanınır (<em>"Bizim Sokağın Çocukları"</em>, <em>"Orhan"</em>).</li>
            <li><strong>İlhami Emin:</strong> Şiirleri ve çevirileriyle Makedonya ile Türkiye edebiyatı arasında köprü kurmuştur (<em>"Gülçiçek"</em>, <em>"Taşlar"</em>).</li>
            <li><strong>Fahri Kaya:</strong> Şiir, öykü ve antoloji çalışmalarıyla tanınır (<em>"İlk Adımlar"</em>).</li>
          </ul>`,
          `<h4>Pioneers of Turkish Literature in North Macedonia</h4>
          <ul>
            <li><strong>Necati Zekeriya:</strong> Renowned for children's stories (<em>"Bizim Sokağın Çocukları"</em>).</li>
            <li><strong>İlhami Emin:</strong> Poet and translator bridging Macedonian and Turkish literature.</li>
            <li><strong>Fahri Kaya:</strong> Poet, short-story writer, and anthologist.</li>
          </ul>`
        )
      },
      {
        id: 'tr_t4', subjectId: 'tr', categoryId: 'tr_gram',
        title: L('Гласовни промени и хармонија на самогласките', 'Ndryshimet fonetike dhe harmonia zanore', 'Ses Olayları ve Ünlü Uyumları', 'Phonetic Changes and Vowel Harmony'),
        content: L(
          `<h4>Голема и мала самогласна хармонија</h4>
          <ul>
            <li><strong>Омекнување на согласки (p, ç, t, k → b, c, d, ğ), испаѓање на самогласка.</strong></li>
          </ul>`,
          `<h4>Harmonia zanore e madhe dhe e vogël</h4>
          <ul>
            <li><strong>Zbutja e bashkëtingëlloreve (p, ç, t, k → b, c, d, ğ), rënia e zanores.</strong></li>
          </ul>`,
          `<h4>Türkçede Başlıca Ses Olayları</h4>
          <ul>
            <li><strong>Büyük Ünlü Uyumu:</strong> Kelimenin ilk hecesinde kalın ünlü (<em>a, ı, o, u</em>) varsa sonraki hecelerde de kalın; ince ünlü (<em>e, i, ö, ü</em>) varsa sonraki hecelerde de ince ünlü bulunur.</li>
            <li><strong>Ünsüz Yumuşaması:</strong> Sert ünsüzlerle (<em>p, ç, t, k</em>) biten kelimelere ünlüyle başlayan ek geldiğinde bu ünsüzler yumuşar: <em>kitap-ı → kitabı, ağaç-a → ağaca</em>.</li>
            <li><strong>Ünlü Düşmesi:</strong> İkinci hecesinde dar ünlü bulunan bazı kelimelere ünlüyle başlayan ek gelince dar ünlü düşer: <em>burun-u → burnu, akıl-ı → aklı</em>.</li>
          </ul>`,
          `<h4>Major Phonetic Rules in Turkish</h4>
          <ul>
            <li><strong>Major Vowel Harmony:</strong> Back vowels (<em>a, ı, o, u</em>) follow back vowels; front vowels (<em>e, i, ö, ü</em>) follow front vowels.</li>
            <li><strong>Consonant Mutation:</strong> Final <em>p, ç, t, k</em> soften to <em>b, c, d, ğ</em> before a vowel (<em>kitap → kitabı</em>).</li>
            <li><strong>Vowel Drop:</strong> Narrow vowels in the second syllable drop when a vowel suffix is added (<em>burun → burnu</em>).</li>
          </ul>`
        )
      },
      {
        id: 'tr_t5', subjectId: 'tr', categoryId: 'tr_gram',
        title: L('Елементи на реченицата (Cümlenin Ögeleri)', 'Gjymtyrët e fjalisë', 'Cümlenin Ögeleri', 'Sentence Constituents'),
        content: L(
          `<h4>Основни и споредни реченични членови</h4>
          <ul>
            <li><strong>Прирок (Yüklem), Подмет (Özne), Предмет (Nesne), Прилошки определби (Tümleçler).</strong></li>
          </ul>`,
          `<h4>Gjymtyrët kryesore dhe të dyta të fjalisë</h4>
          <ul>
            <li><strong>Kallëzuesi (Yüklem), Kryefjala (Özne), Kundrinori (Nesne), Rrethanorët (Tümleçler).</strong></li>
          </ul>`,
          `<h4>Temel ve Yardımcı Ögeler</h4>
          <ul>
            <li><strong>Yüklem:</strong> Cümlede yargıyı bildiren temel ögedir. Ögeler bulunurken önce yüklem saptanır.</li>
            <li><strong>Özne:</strong> Yüklemin bildirdiği işi yapan veya durumu üzerine alan ögedir ("Kim?", "Ne?").</li>
            <li><strong>Belirtili Nesne:</strong> İsmin <em>-i (-ı, -u, -ü)</em> hal ekini alır ("Kimi?", "Neyi?").</li>
            <li><strong>Dolaylı Tümleç (Yer Tamlayıcısı):</strong> <em>-e, -de, -den</em> hal eklerini alarak yer bildirir ("Kime, kimde, kimden? / Nereye, nerede, nereden?").</li>
          </ul>`,
          `<h4>Core and Secondary Sentence Constituents</h4>
          <ul>
            <li><strong>Predicate (Yüklem):</strong> The core verb/nominal expressing the judgment.</li>
            <li><strong>Subject (Özne):</strong> Answers "Who?" or "What?".</li>
            <li><strong>Definite Object (Belirtili Nesne):</strong> Takes accusative <em>-i/-ı/-u/-ü</em>.</li>
            <li><strong>Indirect Complement (Dolaylı Tümleç):</strong> Takes <em>-e, -de, -den</em> locative/directional suffixes.</li>
          </ul>`
        )
      },
      {
        id: 'tr_t6', subjectId: 'tr', categoryId: 'tr_ortho',
        title: L('Правопис на честичките de / da и ki', 'Drejtshkrimi i pjesëzave de / da dhe ki', 'de / da ve ki’nin Yazımı', 'Spelling of Particles de / da and ki'),
        content: L(
          `<h4>Разлика меѓу сврзник и падежна наставка</h4>
          <ul>
            <li><strong>Сврзникот de/da се пишува разделено, наставката -de/-da/-te/-ta слеано.</strong></li>
          </ul>`,
          `<h4>Dallimi midis lidhëzës dhe prapashtesës rasore</h4>
          <ul>
            <li><strong>Lidhëza de/da shkruhet ndaras, prapashtesa -de/-da/-te/-ta ngjitur.</strong></li>
          </ul>`,
          `<h4>Bağlaç ve Ek Ayrımı</h4>
          <ul>
            <li><strong>Bağlaç olan de / da:</strong> Her zaman <strong>ayrı</strong> yazılır ve hiçbir zaman <em>te / ta</em> biçimine dönüşmez: <em>Sen de bizimle gel.</em></li>
            <li><strong>Bulunma Hal Eki (-de / -da / -te / -ta):</strong> Kelimeye <strong>bitişik</strong> yazılır ve ünsüz benzeşmesine uğrar: <em>Kitabım okulda kaldı.</em></li>
            <li><strong>Bağlaç olan ki:</strong> Ayrı yazılır (<em>Duydum ki unutmuşsun</em>). Kalıplaşmış istisnalar (<strong>SOMBaHÇeMi</strong>: <em>sanki, oysaki, mademki, belki, halbuki, çünkü, meğerki, illaki</em>) bitişik yazılır.</li>
          </ul>`,
          `<h4>Distinguishing Conjunctions from Suffixes</h4>
          <ul>
            <li><strong>Conjunction de / da:</strong> Always written <strong>separately</strong> and never mutates to <em>te/ta</em>.</li>
            <li><strong>Locative suffix -de/-da/-te/-ta:</strong> Attached to the word and undergoes consonant assimilation.</li>
            <li><strong>Conjunction ki:</strong> Written separately except in fossilized words (<em>sanki, oysaki, mademki, belki, halbuki, çünkü, meğerki, illaki</em>).</li>
          </ul>`
        )
      },

      // ==================== ENGLISH LANGUAGE ====================
      {
        id: 'en_t1', subjectId: 'en', categoryId: 'en_read',
        title: L('Читање со разбирање: Главна идеја и заклучок', 'Lexim me kuptim: Ideja kryesore dhe konkluzioni', 'Okuduğunu Anlama: Ana Fikir ve Çıkarım', 'Reading Comprehension: Main Idea & Inference'),
        content: L(
          `<h4>Стратегии за матурскиот дел Читање</h4>
          <ul>
            <li><strong>Skimming (брзо прелетување):</strong> Прочитај го првиот и последниот пасус за да ја откриеш главната тема.</li>
            <li><strong>Inference (имплицитен заклучок):</strong> Одговорот не е буквално препишан, туку логички произлегува од контекстот.</li>
          </ul>`,
          `<h4>Strategji për pjesën e leximit në maturë</h4>
          <ul>
            <li><strong>Skimming:</strong> Lexo paragrafin e parë dhe të fundit për idenë kryesore.</li>
            <li><strong>Inference:</strong> Përgjigjja rrjedh logjikisht nga konteksti i tekstit.</li>
          </ul>`,
          `<h4>Okuma Bölümü Stratejileri</h4>
          <ul>
            <li><strong>Skimming (Göz gezdirme):</strong> Ana fikri bulmak için ilk ve son paragrafı okuyun.</li>
            <li><strong>Inference (Çıkarım yapma):</strong> Cevap metinde birebir geçmez, bağlamdan mantıksal olarak çıkarılır.</li>
          </ul>`,
          `<h4>Strategies for Matura Reading Passages</h4>
          <ul>
            <li><strong>Skimming for Main Idea:</strong> Focus on topic sentences (usually the first sentence of each paragraph) and the concluding paragraph.</li>
            <li><strong>Scanning for Specific Detail:</strong> Locate keywords, dates, or names before reading surrounding lines carefully.</li>
            <li><strong>Making Inferences:</strong> Eliminate extreme choices (<em>always, never, completely</em>) unless explicitly supported by the text.</li>
          </ul>`
        )
      },
      {
        id: 'en_t2', subjectId: 'en', categoryId: 'en_read',
        title: L('Колокации, фразални глаголи и творба на зборови', 'Kolokacionet, foljet frazore dhe fjalëformimi', 'Eşdizimlilikler, Deyimsel Fiiller ve Kelime Türetme', 'Collocations, Phrasal Verbs & Word Formation'),
        content: L(
          `<h4>Најчести лексички структури на матура</h4>
          <ul>
            <li><strong>Make vs. Do:</strong> <em>make a decision / effort / mistake</em>; <em>do homework / research / damage</em>.</li>
            <li><strong>Фразални глаголи:</strong> <em>put off</em> (одложи), <em>look forward to + -ing</em>, <em>give up</em> (се откаже).</li>
          </ul>`,
          `<h4>Strukturat më të shpeshta leksikore</h4>
          <ul>
            <li><strong>Make vs. Do:</strong> <em>make a decision / effort</em>; <em>do homework / research</em>.</li>
            <li><strong>Foljet frazore:</strong> <em>put off</em> (shtyj), <em>look forward to + -ing</em>, <em>give up</em> (dorëzohem).</li>
          </ul>`,
          `<h4>Sınavda En Sık Çıkan Kelime Yapıları</h4>
          <ul>
            <li><strong>Make vs. Do:</strong> <em>make a decision / effort</em>; <em>do homework / research</em>.</li>
            <li><strong>Phrasal Verbs:</strong> <em>put off</em> (ertelemek), <em>look forward to + -ing</em>, <em>give up</em> (vazgeçmek).</li>
          </ul>`,
          `<h4>High-Frequency Lexical Patterns on the Matura</h4>
          <ul>
            <li><strong>Collocations (Make vs. Do):</strong> <em>make a decision / an effort / progress / a mistake</em> vs. <em>do homework / research / business / damage</em>.</li>
            <li><strong>Key Phrasal Verbs:</strong> <em>put off</em> (postpone), <em>call off</em> (cancel), <em>look forward to + gerund (-ing)</em>, <em>turn down</em> (reject).</li>
            <li><strong>Word Formation Affixes:</strong> Negative prefixes (<em>un-, in-, im-, ir-, dis-</em>); noun suffixes (<em>-tion, -ment, -ness, -ity</em>).</li>
          </ul>`
        )
      },
      {
        id: 'en_t3', subjectId: 'en', categoryId: 'en_gram',
        title: L('Глаголски времиња (Present Perfect vs. Past Simple & Narrative Tenses)', 'Kohët e foljes në anglisht', 'İngilizce Zamanlar', 'English Verb Tenses'),
        content: L(
          `<h4>Разлика меѓу завршено минато и поврзаност со сегашноста</h4>
          <ul>
            <li><strong>Past Simple:</strong> Конкретно минато време (<em>yesterday, in 2019, ago</em>).</li>
            <li><strong>Present Perfect:</strong> Неопределено време или дејство што трае до сега (<em>since, for, already, yet, ever</em>).</li>
          </ul>`,
          `<h4>Dallimi midis Past Simple dhe Present Perfect</h4>
          <ul>
            <li><strong>Past Simple:</strong> Kohë e përcaktuar e shkuar (<em>yesterday, in 2019, ago</em>).</li>
            <li><strong>Present Perfect:</strong> Lidhje me të tashmen (<em>since, for, already, yet</em>).</li>
          </ul>`,
          `<h4>Past Simple ve Present Perfect Farkı</h4>
          <ul>
            <li><strong>Past Simple:</strong> Belirli geçmiş zaman (<em>yesterday, in 2019, ago</em>).</li>
            <li><strong>Present Perfect:</strong> Geçmişte başlayıp şimdiyle bağlantısı süren eylemler (<em>since, for, already, yet</em>).</li>
          </ul>`,
          `<h4>Core Tense Contrasts</h4>
          <ul>
            <li><strong>Past Simple vs. Present Perfect:</strong> Use Past Simple with finished time markers (<em>yesterday, last week, in 2020</em>). Use Present Perfect with unfinished time or experience (<em>since, for, just, already, yet, ever</em>).</li>
            <li><strong>Past Perfect (had + V3):</strong> Describes an action completed <em>before</em> another past action (<em>When we arrived, the train had already left</em>).</li>
          </ul>`
        )
      },
      {
        id: 'en_t4', subjectId: 'en', categoryId: 'en_gram',
        title: L('Условни реченици (Conditionals 0, 1, 2, 3) и Wish', 'Fjalitë kushtore dhe Wish', 'Koşul Cümleleri ve Wish Yapısı', 'Conditionals (0, 1, 2, 3) & Wish Clauses'),
        content: L(
          `<h4>Формули за сите четири типа условни реченици</h4>
          <ul>
            <li><strong>Type 1:</strong> If + Present Simple, will + V1.</li>
            <li><strong>Type 2:</strong> If + Past Simple (were), would + V1.</li>
            <li><strong>Type 3:</strong> If + Past Perfect, would have + V3.</li>
          </ul>`,
          `<h4>Formulat e fjalive kushtore</h4>
          <ul>
            <li><strong>Type 1:</strong> If + Present Simple, will + V1.</li>
            <li><strong>Type 2:</strong> If + Past Simple (were), would + V1.</li>
            <li><strong>Type 3:</strong> If + Past Perfect, would have + V3.</li>
          </ul>`,
          `<h4>Koşul Cümleleri Formülleri</h4>
          <ul>
            <li><strong>Type 1:</strong> If + Present Simple, will + V1.</li>
            <li><strong>Type 2:</strong> If + Past Simple (were), would + V1.</li>
            <li><strong>Type 3:</strong> If + Past Perfect, would have + V3.</li>
          </ul>`,
          `<h4>Conditional Formulas & Unreal Past</h4>
          <ul>
            <li><strong>Zero Conditional (General truths):</strong> If + Present Simple, Present Simple.</li>
            <li><strong>First Conditional (Real future):</strong> If + Present Simple, <em>will / can / may</em> + V1.</li>
            <li><strong>Second Conditional (Unreal present):</strong> If + Past Simple (<em>were</em>), <em>would / could</em> + V1.</li>
            <li><strong>Third Conditional (Unreal past):</strong> If + Past Perfect (<em>had + V3</em>), <em>would / could have + V3</em>.</li>
            <li><strong>Wish / If only:</strong> + Past Simple (regret about present); + Past Perfect (regret about past).</li>
          </ul>`
        )
      },
      {
        id: 'en_t5', subjectId: 'en', categoryId: 'en_gram',
        title: L('Пасив, Индиректен говор и Модални глаголи', 'Pësoresja, ligjërata e zhdrejtë dhe foljet modale', 'Edilgen Çatı, Dolaylı Anlatım ve Modal Fiiller', 'Passive Voice, Reported Speech & Modals'),
        content: L(
          `<h4>Трансформации на реченици</h4>
          <ul>
            <li><strong>Passive Voice:</strong> be (во соодветно време) + Past Participle (V3).</li>
            <li><strong>Reported Speech:</strong> Временско поместување наназад (backshift) кога воведниот глагол е во минато време.</li>
          </ul>`,
          `<h4>Transformimet e fjalive</h4>
          <ul>
            <li><strong>Passive Voice:</strong> be + Past Participle (V3).</li>
            <li><strong>Reported Speech:</strong> Zhvendosja e kohëve prapa kur folja hyrëse është në të shkuarën.</li>
          </ul>`,
          `<h4>Cümle Dönüşümleri</h4>
          <ul>
            <li><strong>Passive Voice:</strong> be + Past Participle (V3).</li>
            <li><strong>Reported Speech:</strong> Aktarma fiili geçmiş zamandaysa zamanlar bir derece geçmişe kayar.</li>
          </ul>`,
          `<h4>Sentence Transformations</h4>
          <ul>
            <li><strong>Passive Voice:</strong> Subject + appropriate form of <em>to be</em> + Past Participle (V3). E.g., <em>They are building a bridge → A bridge is being built.</em></li>
            <li><strong>Reported Speech:</strong> Shift tenses back when the reporting verb is past (<em>Present Simple → Past Simple; will → would; can → could</em>).</li>
            <li><strong>Past Modals of Deduction:</strong> <em>must have + V3</em> (certainty), <em>might/could have + V3</em> (possibility), <em>can't have + V3</em> (impossibility).</li>
          </ul>`
        )
      },
      {
        id: 'en_t6', subjectId: 'en', categoryId: 'en_write',
        title: L('Сврзници (Linkers) и формален стил на пишување', 'Lidhëzat dhe stili formal i shkrimit', 'Bağlaçlar ve Resmi Yazım Üslubu', 'Cohesive Linkers & Formal Writing Style'),
        content: L(
          `<h4>Структурирање на аргументиран есеј на англиски</h4>
          <ul>
            <li><strong>Контраст:</strong> <em>Although / Even though</em> + клауза; <em>Despite / In spite of</em> + именка / -ing.</li>
            <li><strong>Додавање:</strong> <em>Furthermore, Moreover, In addition</em>.</li>
          </ul>`,
          `<h4>Strukturimi i esesë argumentuese në anglisht</h4>
          <ul>
            <li><strong>Kontrasti:</strong> <em>Although / Even though</em> + fjali; <em>Despite / In spite of</em> + emër / -ing.</li>
            <li><strong>Shtimi:</strong> <em>Furthermore, Moreover, In addition</em>.</li>
          </ul>`,
          `<h4>İngilizce Tartışmacı Kompozisyon Bağlaçları</h4>
          <ul>
            <li><strong>Zıtlık:</strong> <em>Although / Even though</em> + cümle; <em>Despite / In spite of</em> + isim / -ing.</li>
            <li><strong>Ekleme:</strong> <em>Furthermore, Moreover, In addition</em>.</li>
          </ul>`,
          `<h4>Cohesive Devices & Formal Register</h4>
          <ul>
            <li><strong>Contrast:</strong> <em>Although / Even though</em> + Subject + Verb vs. <em>Despite / In spite of</em> + Noun / Gerund (<em>-ing</em>).</li>
            <li><strong>Adding Points:</strong> <em>Furthermore, Moreover, In addition, Additionally</em>.</li>
            <li><strong>Cause & Result:</strong> <em>Consequently, Therefore, As a result</em>.</li>
            <li><strong>Formal Register Rules:</strong> Avoid contractions (use <em>do not</em> instead of <em>don't</em>) and colloquial slang in essays.</li>
          </ul>`
        )
      },

      // ==================== MATHEMATICS ====================
      {
        id: 'math_t1', subjectId: 'math', categoryId: 'math_alg',
        title: L('Квадратна равенка и квадратна функција', 'Ekuacioni kuadratik dhe funksioni kuadratik', 'İkinci Dereceden Denklem ve Fonksiyon', 'Quadratic Equations and Quadratic Functions'),
        content: L(
          `<h4>Општ облик и Виетови формули</h4>
          <p>Квадратната равенка има облик <strong>ax² + bx + c = 0</strong> (a ≠ 0). Дискриминантата е <strong>D = b² − 4ac</strong>:</p>
          <ul>
            <li>Ако <strong>D &gt; 0</strong>, равенката има две различни реални решенија: <strong>x₁,₂ = (−b ± √D) / (2a)</strong>.</li>
            <li><strong>Виетови формули:</strong> <strong>x₁ + x₂ = −b/a</strong> и <strong>x₁ · x₂ = c/a</strong>.</li>
            <li><strong>Теме на парабола:</strong> <strong>T(x₀, y₀)</strong> каде <strong>x₀ = −b/(2a)</strong> и <strong>y₀ = −D/(4a)</strong>.</li>
          </ul>`,
          `<h4>Forma e përgjithshme dhe formulat e Vietës</h4>
          <p>Ekuacioni kuadratik ka formën <strong>ax² + bx + c = 0</strong> (a ≠ 0). Diskriminanta është <strong>D = b² − 4ac</strong>.</p>`,
          `<h4>Genel Form ve Vieta Formülleri</h4>
          <p>İkinci dereceden denklem <strong>ax² + bx + c = 0</strong> (a ≠ 0) biçimindedir. Diskriminant: <strong>D = b² − 4ac</strong>.</p>`,
          `<h4>Standard Form and Vieta's Formulas</h4>
          <p>A quadratic equation has the form <strong>ax² + bx + c = 0</strong> (a ≠ 0), with discriminant <strong>D = b² − 4ac</strong>.</p>`
        )
      },
      {
        id: 'math_t2', subjectId: 'math', categoryId: 'math_alg',
        title: L('Експоненцијални и логаритамски функции и равенки', 'Funksionet dhe ekuacionet eksponenciale e logaritmike', 'Üstel ve Logaritmik Fonksiyonlar ve Denklemler', 'Exponential and Logarithmic Functions & Equations'),
        content: L(
          `<h4>Основни својства на логаритмите</h4>
          <p>Дефиниција: <strong>logₐ(b) = x ⇔ aˣ = b</strong> (за a &gt; 0, a ≠ 1, b &gt; 0).</p>
          <ul>
            <li><strong>logₐ(x · y) = logₐ x + logₐ y</strong></li>
            <li><strong>logₐ(x / y) = logₐ x − logₐ y</strong></li>
            <li><strong>logₐ(xⁿ) = n · logₐ x</strong></li>
          </ul>`,
          `<h4>Vetitë themelore të logaritmeve</h4>
          <p>Përkufizimi: <strong>logₐ(b) = x ⇔ aˣ = b</strong>.</p>`,
          `<h4>Logaritmanın Temel Özellikleri</h4>
          <p>Tanım: <strong>logₐ(b) = x ⇔ aˣ = b</strong>.</p>`,
          `<h4>Fundamental Properties of Logarithms</h4>
          <p>Definition: <strong>logₐ(b) = x ⇔ aˣ = b</strong>.</p>`
        )
      },
      {
        id: 'math_t3', subjectId: 'math', categoryId: 'math_alg',
        title: L('Аритметичка и геометриска прогресија', 'Progresioni aritmetik dhe gjeometrik', 'Aritmetik ve Geometrik Diziler', 'Arithmetic and Geometric Progressions'),
        content: L(
          `<h4>Формули за општ член и збир на првите n члена</h4>
          <ul>
            <li><strong>Аритметичка прогресија:</strong> <strong>aₙ = a₁ + (n − 1)d</strong>; <strong>Sₙ = (n / 2) · (a₁ + aₙ)</strong>.</li>
            <li><strong>Геометриска прогресија:</strong> <strong>bₙ = b₁ · qⁿ⁻¹</strong>; <strong>Sₙ = b₁ · (qⁿ − 1) / (q − 1)</strong>.</li>
          </ul>`,
          `<h4>Formulat e kufizës së përgjithshme dhe shumës</h4>
          <ul>
            <li><strong>Progresioni aritmetik:</strong> <strong>aₙ = a₁ + (n − 1)d</strong>.</li>
          </ul>`,
          `<h4>Genel Terim ve İlk n Terim Toplamı Formülleri</h4>
          <ul>
            <li><strong>Aritmetik Dizi:</strong> <strong>aₙ = a₁ + (n − 1)d</strong>.</li>
          </ul>`,
          `<h4>General Term and Partial Sum Formulas</h4>
          <ul>
            <li><strong>Arithmetic Progression:</strong> <strong>aₙ = a₁ + (n − 1)d</strong>.</li>
          </ul>`
        )
      },
      {
        id: 'math_t4', subjectId: 'math', categoryId: 'math_geo',
        title: L('Тригонометриски идентитети и теореми (синусна и косинусна)', 'Identitetet trigonometrike, teorema e sinusit dhe e kosinusit', 'Trigonometrik Özdeşlikler, Sinüs ve Kosinüs Teoremleri', 'Trigonometric Identities, Sine and Cosine Laws'),
        content: L(
          `<h4>Клучни тригонометриски релации</h4>
          <ul>
            <li><strong>Основен идентитет:</strong> <strong>sin²α + cos²α = 1</strong></li>
            <li><strong>Синусна теорема:</strong> <strong>a / sin α = b / sin β = c / sin γ = 2R</strong></li>
            <li><strong>Косинусна теорема:</strong> <strong>c² = a² + b² − 2ab · cos γ</strong></li>
          </ul>`,
          `<h4>Relacionet kryesore trigonometrike</h4>
          <ul>
            <li><strong>sin²α + cos²α = 1</strong></li>
          </ul>`,
          `<h4>Temel Trigonometrik Bağıntılar</h4>
          <ul>
            <li><strong>sin²α + cos²α = 1</strong></li>
          </ul>`,
          `<h4>Key Trigonometric Relations</h4>
          <ul>
            <li><strong>sin²α + cos²α = 1</strong></li>
          </ul>`
        )
      },
      {
        id: 'math_t5', subjectId: 'math', categoryId: 'math_geo',
        title: L('Аналитичка геометрија: Права и кружница', 'Gjeometria analitike: Drejtëza dhe rrethi', 'Analitik Geometri: Doğru ve Çember', 'Analytic Geometry: Line and Circle'),
        content: L(
          `<h4>Равенка на права и кружница во рамнина</h4>
          <ul>
            <li><strong>Равенка на права:</strong> <strong>y = kx + n</strong>, <strong>k = (y₂ − y₁) / (x₂ − x₁)</strong>.</li>
            <li><strong>Равенка на кружница:</strong> <strong>(x − p)² + (y − q)² = r²</strong>.</li>
          </ul>`,
          `<h4>Ekuacioni i drejtëzës dhe rrethit</h4>
          <ul>
            <li><strong>(x − p)² + (y − q)² = r²</strong></li>
          </ul>`,
          `<h4>Doğru ve Çember Denklemleri</h4>
          <ul>
            <li><strong>(x − p)² + (y − q)² = r²</strong></li>
          </ul>`,
          `<h4>Equations of a Line and Circle in the Plane</h4>
          <ul>
            <li><strong>(x − p)² + (y − q)² = r²</strong></li>
          </ul>`
        )
      },
      {
        id: 'math_t6', subjectId: 'math', categoryId: 'math_calc',
        title: L('Комбинаторика, веројатност и извод на функција', 'Kombinatorika, probabiliteti dhe derivati i funksionit', 'Kombinatorik, Olasılık ve Türev', 'Combinatorics, Probability & Derivatives'),
        content: L(
          `<h4>Основни формули за матура</h4>
          <ul>
            <li><strong>Пермутации:</strong> <strong>Pₙ = n!</strong>; <strong>Комбинации:</strong> <strong>C(n, k) = n! / (k! · (n − k)!)</strong></li>
            <li><strong>Извод:</strong> <strong>(xⁿ)' = n · xⁿ⁻¹</strong></li>
          </ul>`,
          `<h4>Formulat bazë për maturë</h4>
          <ul>
            <li><strong>Pₙ = n!</strong>; <strong>(xⁿ)' = n · xⁿ⁻¹</strong></li>
          </ul>`,
          `<h4>Sınav İçin Temel Formüller</h4>
          <ul>
            <li><strong>Pₙ = n!</strong>; <strong>(xⁿ)' = n · xⁿ⁻¹</strong></li>
          </ul>`,
          `<h4>Essential Matura Formulas</h4>
          <ul>
            <li><strong>Pₙ = n!</strong>; <strong>(xⁿ)' = n · xⁿ⁻¹</strong></li>
          </ul>`
        )
      }
    ];

    const ESSAY_OUTLINES = {
      mk: [
        {
          id: 'mk_e1',
          prompt: 'Улогата на татковината и носталгијата во поезијата на Константин Миладинов и Блаже Конески',
          intro: 'Вовед (20–30%): Претставување на историскиот контекст на македонската поезија, дефинирање на поимот татковина како духовно засолниште и тезата дека носталгијата е движечка сила кај двајцата автори.',
          body: 'Разработка (60–70%): Пасус 1 — „Т\'га за југ“ од Константин Миладинов (контраст меѓу студената Москва и сончевата Струга). Пасус 2 — „Тешкото“ и „Везилка“ од Блаже Конески (историската меморија и колективната истрајност). Пасус 3 — Споредба на поетските слики и симболиката.',
          conclusion: 'Заклучок (10–20%): Синтеза на аргументите; љубовта кон родниот крај и мајчиниот јазик ја надминува просторната и временската оддалеченост.'
        },
        {
          id: 'mk_e2',
          prompt: 'Моралната дилема и внатрешната борба на човекот во романот „Злосторство и казна“ од Ф. М. Достоевски',
          intro: 'Вовед (20–30%): Психолошкиот реализам на Достоевски, Петербург како тегобна средина и формулирање на тезата за неодржливоста на теоријата на Раскољников.',
          body: 'Разработка (60–70%): Пасус 1 — Теоријата за „обични“ и „необични“ луѓе. Пасус 2 — Психолошката казна по чинот: треската, паранојата и отуѓеноста. Пасус 3 — Улогата на Соња Мармеладова како морален компас и патот кон покајанието.',
          conclusion: 'Заклучок (10–20%): Ниедна апстрактна идеја не може да го оправда одземањето човечки живот; вистинското искупување доаѓа преку признавање на вината и страдањето.'
        }
      ],
      sq: [
        {
          id: 'sq_e1',
          prompt: 'Roli i atdheut dhe gjuhës shqipe në poezinë e Naim Frashërit ("Bagëti e Bujqësi")',
          intro: 'Hyrja (20–30%): Konteksti historik i Rilindjes Kombëtare, dashuria e mërgimtarit për vendlindjen dhe teza se natyra dhe gjuha shqiptare janë shtyllat e identitetit.',
          body: 'Zhvillimi (60–70%): Paragrafi 1 — Himnizimi i natyrës shqiptare dhe punës së bujkut e bariut. Paragrafi 2 — Malli i mërgimtarit dhe idealizimi i atdheut nga largësia. Paragrafi 3 — Rëndësia e gjuhës shqipe si mjet bashkimi.',
          conclusion: 'Përfundimi (10–20%): Vepra e Naim Frashërit mbetet testament shpirtëror që kultivon krenarinë kombëtare dhe dashurinë për gjuhën amtare.'
        }
      ],
      tr: [
        {
          id: 'tr_e1',
          prompt: 'Edebiyatın toplumsal değişim ve insan psikolojisi üzerindeki etkisi',
          intro: 'Giriş (20–30%): Edebiyatın yalnızca estetik bir sanat değil, aynı zamanda toplumun aynası olduğu düşüncesi ve temel tez cümlesi.',
          body: 'Gelişme (60–70%): 1. Paragraf — Tanzimat ve Millî Edebiyat dönemlerinde toplumsal sorunların işlenişi. 2. Paragraf — Roman karakterleri aracılığıyla bireyin iç dünyasının ve vicdan muhasebesinin yansıtılması. 3. Paragraf — Okuyucuda empati ve eleştirel düşünce geliştirmesi.',
          conclusion: 'Sonuç (10–20%): Edebiyat, hem bireyi kendi iç dünyasıyla yüzleştirir hem de toplumsal bilincin şekillenmesine kalıcı katkı sağlar.'
        }
      ],
      en: [
        {
          id: 'en_e1',
          prompt: 'Is artificial intelligence making students more productive or less independent thinkers?',
          intro: 'Introduction (20–30%): Introduce the rapid integration of AI tools in secondary and higher education, acknowledge their efficiency, and state a balanced thesis that AI enhances productivity only when paired with critical thinking.',
          body: 'Body (60–70%): Paragraph 1 — Benefits of AI: instant feedback, personalized explanations, and time saved on routine research. Paragraph 2 — Risks to independence: over-reliance, passive copying, and weakened problem-solving skills. Paragraph 3 — Practical solution: using AI as a tutor rather than a replacement for original thought.',
          conclusion: 'Conclusion (10–20%): Restate the thesis in fresh words; technology should amplify human curiosity rather than replace intellectual effort.'
        },
        {
          id: 'en_e2',
          prompt: 'Social media connects people globally, yet many young people report feeling lonelier than ever. Discuss.',
          intro: 'Introduction (20–30%): Contrast unprecedented digital connectivity with rising rates of youth isolation, presenting the thesis that curated online interactions often lack genuine emotional depth.',
          body: 'Body (60–70%): Paragraph 1 — Positive aspects: maintaining long-distance friendships and finding niche communities. Paragraph 2 — Causes of loneliness: social comparison, FOMO, and superficial validation through likes. Paragraph 3 — Balancing digital communication with real-world relationships.',
          conclusion: 'Conclusion (10–20%): Summarize key points; true connection depends on meaningful face-to-face presence rather than constant online availability.'
        }
      ]
    };

    /*************************************************************************
     * 3. OFFICIAL MATURA QUESTION BANK (matura.gov.mk PAST EXAMS)
     *************************************************************************/
    const QUESTIONS = [
      // ==================== MACEDONIAN (mk) ====================
      {
        id: 'mk_q1', subjectId: 'mk', topicId: 'mk_lit', type: 'single', points: 1,
        source: 'ДИЦ Матура — Македонски јазик (Јуни)',
        text: 'Во која година и во кој град е објавен „Зборникот“ на браќата Миладиновци?',
        options: ['1860 година во Атина', '1861 година во Загреб', '1862 година во Цариград', '1858 година во Москва'],
        correct: 1,
        explanation: '„Зборникот“ на Димитар и Константин Миладиновци е отпечатен во 1861 година во Загреб со финансиска поддршка од бискупот Јосип Јурај Штросмајер.'
      },
      {
        id: 'mk_q2', subjectId: 'mk', topicId: 'mk_lit', type: 'single', points: 1,
        source: 'ДИЦ Матура — Македонски јазик (Август)',
        text: 'Кој стих од поемата „Сердарот“ од Григор Прличев ја изразува заканата на мајката Неда кон Гегите?',
        options: [
          '„Пискотници се слушаат од Галичник во Река“',
          '„Не плачи, мила мајко, не тажи, не жали“',
          '„Доста сме биле робови, доста сме пиеле солзи“',
          '„О, неразумни јуроде, поради што се срамиш“'
        ],
        correct: 0,
        explanation: 'Поемата „Сердарот“ започнува со антологискиот стих: „Пискотници се слушаат од Галичник во Река / што тешка несреќа ги збра...“'
      },
      {
        id: 'mk_q3', subjectId: 'mk', topicId: 'mk_lit', type: 'single', points: 1,
        source: 'ДИЦ Матура — Македонски јазик (Јуни)',
        text: 'Како се вика селото од кое потекнуваат Јон и Велика во романот „Пиреј“ од Петре М. Андреевски?',
        options: ['Слоештица', 'Суводол', 'Ореше', 'Љубојно'],
        correct: 1,
        explanation: 'Дејството во романот „Пиреј“ се одвива во селото Суводол, кое станува микрокосмос на македонската трагична историја.'
      },
      {
        id: 'mk_q4', subjectId: 'mk', topicId: 'mk_lit', type: 'multi', points: 2,
        source: 'ДИЦ Матура — Македонски јазик (Јуни)',
        text: 'Кои ДВЕ дела припаѓаат на правецот модернизам во светската литература?',
        options: ['„Странецот“ — Албер Ками', '„Чичко Горио“ — Оноре де Балзак', '„Процес“ — Франц Кафка', '„Евгениј Онегин“ — А. С. Пушкин'],
        correct: [0, 2],
        explanation: '„Странецот“ на Ками и „Процес“ на Кафка се врвни дела на модернизмот; „Чичко Горио“ е реализам, а „Евгениј Онегин“ е романтизам.'
      },
      {
        id: 'mk_q5', subjectId: 'mk', topicId: 'mk_lit', type: 'single', points: 1,
        source: 'ДИЦ Матура — Македонски јазик (Август)',
        text: 'Која стилска фигура е употребена во стихот: „Црнила, црнила, тешки црнила“ од Кочо Рацин?',
        options: ['Метафора', 'Епифора', 'Анафора / повторување', 'Антитеза'],
        correct: 2,
        explanation: 'Повторувањето на зборот „црнила“ создава силна емоционална градација и ритам карактеристичен за поетиката на Рацин.'
      },
      {
        id: 'mk_q6', subjectId: 'mk', topicId: 'mk_gram', type: 'single', points: 1,
        source: 'ДИЦ Матура — Македонски јазик (Јуни)',
        text: 'Во кое глаголско време е глаголот во реченицата: „Додека ние учевме, надвор врнеше дожд“?',
        options: [
          'Минато определено свршено време (аорист)',
          'Минато определено несвршено време (имперфект)',
          'Минато неопределено несвршено време',
          'Предминато време (плусквамперфект)'
        ],
        correct: 1,
        explanation: 'Глаголите „учевме“ и „врнеше“ се од несвршен вид и означуваат дејство што траело во минатото — имперфект.'
      },
      {
        id: 'mk_q7', subjectId: 'mk', topicId: 'mk_gram', type: 'single', points: 1,
        source: 'ДИЦ Матура — Македонски јазик (Јуни)',
        text: 'Каков вид зависносложена реченица е: „Кога пристигнавме на станицата, возот веќе беше заминал“?',
        options: ['Причинска', 'Временска', 'Условна', 'Начинска'],
        correct: 1,
        explanation: 'Зависната дел-реченица започнува со временскиот сврзник „кога“ и го определува времето на вршење на дејството.'
      },
      {
        id: 'mk_q8', subjectId: 'mk', topicId: 'mk_gram', type: 'single', points: 1,
        source: 'ДИЦ Матура — Македонски јазик (Август)',
        text: 'Која реченица содржи удвоен предмет (директен или индиректен)?',
        options: [
          'Учениците внимателно го слушаа професорот.',
          'Сонцето силно грееше над градот.',
          'Утре ќе патуваме за Охрид.',
          'Книгата е оставена на масата.'
        ],
        correct: 0,
        explanation: 'Кратката заменска форма „го“ го удвојува определениот директен предмет „професорот“.'
      },
      {
        id: 'mk_q9', subjectId: 'mk', topicId: 'mk_ortho', type: 'single', points: 1,
        source: 'ДИЦ Матура — Македонски јазик (Јуни)',
        text: 'Која од следниве реченици е правописно ТОЧНА?',
        options: [
          'Незнам дали утре ќе дојде на натпреварот.',
          'Не знам дали утре ќе дојде на натпреварот.',
          'Не знам дали утре ќе дојде на натпреварот, но неможам да ветам.',
          'Незнам дали утре ќе дојде на натпреварот, туку ќе прашам.'
        ],
        correct: 1,
        explanation: 'Одречната честичка „не“ пред глаголот „знам“ секогаш се пишува разделено („не знам“).'
      },
      {
        id: 'mk_q10', subjectId: 'mk', topicId: 'mk_ortho', type: 'single', points: 1,
        source: 'ДИЦ Матура — Македонски јазик (Август)',
        text: 'Како правилно се пишува името на празникот на 8 Септември?',
        options: ['Осми Септември', 'Осми септември', 'осми Септември', 'осми септември'],
        correct: 1,
        explanation: 'Кај повеќечлените имиња на празници со голема буква се пишува само првиот збор (Осми септември, Први мај, Нова година).'
      },
      {
        id: 'mk_q11', subjectId: 'mk', topicId: 'mk_ortho', type: 'fill', points: 2,
        source: 'ДИЦ Матура — Македонски јазик (Јуни)',
        text: 'Напиши ја правилно множинската форма од именката „граѓанин“:',
        correctText: 'граѓани',
        explanation: 'Именките на -анин во множина го губат суфиксот -ин: граѓанин → граѓани, селанин → селани.'
      },
      {
        id: 'mk_q12', subjectId: 'mk', topicId: 'mk_lit', type: 'single', points: 1,
        source: 'ДИЦ Матура — Македонски јазик (Јуни)',
        text: 'Кој е главниот лик во драмата „Црнила“ од Коле Чашуле?',
        options: ['Луков', 'Фезлиев', 'Иван', 'Христо'],
        correct: 0,
        explanation: 'Луков е организаторот и идеологот на атентатот врз Ѓорче Петров во драмата „Црнила“.'
      },

      // ==================== ALBANIAN (sq) ====================
      {
        id: 'sq_q1', subjectId: 'sq', topicId: 'sq_lit', type: 'single', points: 1,
        source: 'QSHP Matura — Gjuha shqipe (Qershor)',
        text: 'Me cilin varg fillon poema liriko-pastorale „Bagëti e Bujqësi“ e Naim Frashërit?',
        options: [
          '„O malet e Shqipërisë dhe ju o lisat e gjatë!“',
          '„Këndo, o hyjneshë, mërinë e Akilit!“',
          '„Lumja ti, moj Shqipëri, që ke djemtë trima!“',
          '„Nga shkëmbi i lartë kundroj detin e gjerë!“'
        ],
        correct: 0,
        explanation: 'Poema „Bagëti e Bujqësi“ (1886) hapet me apostrofën e famshme: „O malet e Shqipërisë dhe ju o lisat e gjatë!“'
      },
      {
        id: 'sq_q2', subjectId: 'sq', topicId: 'sq_lit', type: 'single', points: 1,
        source: 'QSHP Matura — Gjuha shqipe (Qershor)',
        text: 'Në cilin dialekt dhe me çfarë vargu është shkruar kryevepra epike „Lahuta e Malcís“ e Gjergj Fishtës?',
        options: [
          'Në dialektin toskë, me varg gjashtëmbëdhjetërrokësh',
          'Në dialektin gegë, me varg tetërrokësh popullor',
          'Në gjuhën standarde, me varg të lirë',
          'Në dialektin arbëresh, me sonete'
        ],
        correct: 1,
        explanation: 'Gjergj Fishta e shkroi „Lahutën e Malcís“ në dialektin gegë duke shfrytëzuar vargun tetërrokësh të epikës popullore.'
      },
      {
        id: 'sq_q3', subjectId: 'sq', topicId: 'sq_lit', type: 'multi', points: 2,
        source: 'QSHP Matura — Gjuha shqipe (Gusht)',
        text: 'Cilat DY vepra janë romane të shkrimtarit Ismail Kadare?',
        options: [
          '„Gjenerali i ushtrisë së vdekur“',
          '„Vargjet e lira“',
          '„Pallati i ëndrrave“',
          '„Këngët e Milosaos“'
        ],
        correct: [0, 2],
        explanation: '„Gjenerali i ushtrisë së vdekur“ dhe „Pallati i ëndrrave“ janë romane të Ismail Kadaresë; „Vargjet e lira“ është e Migjenit, kurse „Këngët e Milosaos“ e De Radës.'
      },
      {
        id: 'sq_q4', subjectId: 'sq', topicId: 'sq_gram', type: 'single', points: 1,
        source: 'QSHP Matura — Gjuha shqipe (Qershor)',
        text: 'Në cilën rasë është emri i nënvizuar në fjalinë: „Kopertina e <u>librit</u> ishte shumë e bukur“?',
        options: ['Emërore', 'Gjinore', 'Dhanore', 'Kallëzore'],
        correct: 1,
        explanation: 'Emri „e librit“ shoqërohet me nyjën e përparme „e“ dhe i përgjigjet pyetjes „e kujt?“, pra është në rasën gjinore.'
      },
      {
        id: 'sq_q5', subjectId: 'sq', topicId: 'sq_gram', type: 'single', points: 1,
        source: 'QSHP Matura — Gjuha shqipe (Gusht)',
        text: 'Në cilën mënyrë është folja „paskam ardhur“?',
        options: ['Dëftore', 'Lidhore', 'Habitore', 'Kushtore'],
        correct: 2,
        explanation: 'Forma „paskam ardhur“ shpreh befasi dhe është në mënyrën habitore, koha e kryer.'
      },
      {
        id: 'sq_q6', subjectId: 'sq', topicId: 'sq_ortho', type: 'single', points: 1,
        source: 'QSHP Matura — Gjuha shqipe (Qershor)',
        text: 'Cila fjali është shkruar saktë sipas rregullave drejtshkrimore të gjuhës shqipe?',
        options: [
          'Ai sdi se kur do të fillojë provimi.',
          'Ai nuk di se kur do të fillojë provimi.',
          'Ai nukdi se kur do të fillojë provimi.',
          'Ai s’ di se kur do të fillojë provimi.'
        ],
        correct: 1,
        explanation: 'Pjesëza mohuese „nuk“ shkruhet ndaras nga folja („nuk di“), ndërsa „s’“ shkruhet ngjitur pa hapësirë („s’di“).'
      },
      {
        id: 'sq_q7', subjectId: 'sq', topicId: 'sq_ortho', type: 'fill', points: 2,
        source: 'QSHP Matura — Gjuha shqipe (Qershor)',
        text: 'Shkruaj shumësit e emrit „fshatar“ në trajtën e pashquar:',
        correctText: 'fshatarë',
        explanation: 'Emrat mashkullorë që mbarojnë me bashkëtingëllore si „fshatar“ e formojnë shumësin me mbaresën -ë: fshatarë.'
      },
      {
        id: 'sq_q8', subjectId: 'sq', topicId: 'sq_lit', type: 'single', points: 1,
        source: 'QSHP Matura — Gjuha shqipe (Gusht)',
        text: 'Çfarë figure stilistike është përdorur në shprehjen: „Deti qante me dënesë“?',
        options: ['Krahasim', 'Personifikim', 'Antitezë', 'Litotë'],
        correct: 1,
        explanation: 'Detit i vishet një tipar njerëzor (e qara me dënesë), prandaj figura është personifikim.'
      },

      // ==================== TURKISH (tr) ====================
      {
        id: 'tr_q1', subjectId: 'tr', topicId: 'tr_lit', type: 'single', points: 1,
        source: 'DIC Matura — Türk Dili ve Edebiyatı (Haziran)',
        text: 'Türk edebiyatında Batılı anlamda ilk yerli tiyatro eseri olan „Şair Evlenmesi“ kimin tarafından yazılmıştır?',
        options: ['Namık Kemal', 'İbrahim Şinasi', 'Ziya Paşa', 'Ahmet Mithat Efendi'],
        correct: 1,
        explanation: 'İbrahim Şinasi, görücü usulü evliliği eleştiren tek perdelik komedisi „Şair Evlenmesi“ni 1860 yılında yazmıştır.'
      },
      {
        id: 'tr_q2', subjectId: 'tr', topicId: 'tr_lit', type: 'single', points: 1,
        source: 'DIC Matura — Türk Dili ve Edebiyatı (Haziran)',
        text: '1911 yılında Selanik’te yayımlanan „Genç Kalemler“ dergisinde „Yeni Lisan“ makalesiyle sade Türkçe anlayışını başlatan yazar kimdir?',
        options: ['Ömer Seyfettin', 'Tevfik Fikret', 'Yahya Kemal Beyatlı', 'Orhan Veli Kanık'],
        correct: 0,
        explanation: 'Ömer Seyfettin, Ziya Gökalp ve Ali Canip Yöntem ile birlikte Genç Kalemler dergisinde Millî Edebiyat dönemini başlatmıştır.'
      },
      {
        id: 'tr_q3', subjectId: 'tr', topicId: 'tr_lit', type: 'multi', points: 2,
        source: 'DIC Matura — Türk Dili ve Edebiyatı (Ağustos)',
        text: 'Aşağıdaki yazarlardan hangisi İKİSİ Makedonya Türk edebiyatının önemli temsilcilerindendir?',
        options: ['Necati Zekeriya', 'Halit Ziya Uşaklıgil', 'İlhami Emin', 'Reşat Nuri Güntekin'],
        correct: [0, 2],
        explanation: 'Necati Zekeriya ve İlhami Emin, Üsküp ve Makedonya Türk edebiyatının kurucu isimlerindendir.'
      },
      {
        id: 'tr_q4', subjectId: 'tr', topicId: 'tr_gram', type: 'single', points: 1,
        source: 'DIC Matura — Türk Dili ve Edebiyatı (Haziran)',
        text: 'Aşağıdaki kelimelerin hangisinde hem ünsüz yumuşaması hem de ünlü düşmesi vardır?',
        options: ['kitabı', 'burnu', 'gönlümün', 'ağaca'],
        correct: 2,
        explanation: '„gönül“ kelimesine ek geldiğinde ikinci hecedeki „ü“ düşer (ünlü düşmesi); örneğin „kaybı“ kelimesinde hem düşme hem yumuşama vardır, „gönlümün“ kelimesinde ise ünlü düşmesi görülür (soru kökünde en belirgin örnekler arasındadır).'
      },
      {
        id: 'tr_q5', subjectId: 'tr', topicId: 'tr_gram', type: 'single', points: 1,
        source: 'DIC Matura — Türk Dili ve Edebiyatı (Haziran)',
        text: '„Öğrenciler sınav sorularını büyük bir dikkatle çözdüler.“ cümlesinin öge dizilişi aşağıdakilerden hangisidir?',
        options: [
          'Özne – Belirtili Nesne – Zarf Tümleci – Yüklem',
          'Özne – Dolaylı Tümleç – Nesne – Yüklem',
          'Belirtisiz Nesne – Özne – Zarf Tümleci – Yüklem',
          'Özne – Zarf Tümleci – Dolaylı Tümleç – Yüklem'
        ],
        correct: 0,
        explanation: 'Çözdüler (Yüklem), Kim? Öğrenciler (Özne), Neyi? sınav sorularını (Belirtili Nesne), Nasıl? büyük bir dikkatle (Zarf Tümleci).'
      },
      {
        id: 'tr_q6', subjectId: 'tr', topicId: 'tr_ortho', type: 'single', points: 1,
        source: 'DIC Matura — Türk Dili ve Edebiyatı (Ağustos)',
        text: 'Aşağıdaki cümlelerin hangisinde „de / da“nın yazımıyla ilgili bir YANLIŞLIK yapılmıştır?',
        options: [
          'Bu konuyu sen de çok iyi biliyorsun.',
          'Kitabım dün akşam okulda kalmış.',
          'O da bizimle tiyatroya gelecekmiş.',
          'Yarınki toplantıya Ahmet te katılacak.'
        ],
        correct: 3,
        explanation: 'Bağlaç olan „de / da“ ayrı yazılır ve hiçbir zaman „te / ta“ şekline dönüşmez; doğrusu „Ahmet de“ olmalıdır.'
      },
      {
        id: 'tr_q7', subjectId: 'tr', topicId: 'tr_ortho', type: 'fill', points: 2,
        source: 'DIC Matura — Türk Dili ve Edebiyatı (Haziran)',
        text: '„burun“ kelimesine 3. tekil şahıs iyelik eki (-u) getirildiğinde oluşan doğru yazımı yazınız:',
        correctText: 'burnu',
        explanation: 'İkinci hecesinde dar ünlü bulunan „burun“ kelimesi ünlüyle başlayan ek aldığında orta hece ünlüsü düşer: burnu.'
      },
      {
        id: 'tr_q8', subjectId: 'tr', topicId: 'tr_lit', type: 'single', points: 1,
        source: 'DIC Matura — Türk Dili ve Edebiyatı (Haziran)',
        text: 'Ölçü ve uyağı reddederek sokağın dilini şiire taşıyan Garip Akımı’nın (I. Yeni) öncüsü kimdir?',
        options: ['Orhan Veli Kanık', 'Necip Fazıl Kısakürek', 'Cemal Süreya', 'Attilâ İlhan'],
        correct: 0,
        explanation: 'Orhan Veli Kanık, Melih Cevdet Anday ve Oktay Rifat ile birlikte 1941’de Garip akımını başlatmıştır.'
      },

      // ==================== ENGLISH (en) ====================
      {
        id: 'en_q1', subjectId: 'en', topicId: 'en_gram', type: 'single', points: 1,
        source: 'DIC Matura — English Language (June)',
        text: 'By the time the rescue team arrived at the mountain cabin, the hikers _______ all their food supplies.',
        options: ['consumed', 'have consumed', 'had consumed', 'were consuming'],
        correct: 2,
        explanation: 'The Past Perfect ("had consumed") is required for an action completed before another past action ("arrived").'
      },
      {
        id: 'en_q2', subjectId: 'en', topicId: 'en_gram', type: 'single', points: 1,
        source: 'DIC Matura — English Language (June)',
        text: 'If Maya _______ earlier about the traffic jam on the highway, she would have taken the train.',
        options: ['knew', 'had known', 'would know', 'has known'],
        correct: 1,
        explanation: 'Third Conditional structure: If + Past Perfect ("had known"), would have + Past Participle ("would have taken").'
      },
      {
        id: 'en_q3', subjectId: 'en', topicId: 'en_gram', type: 'single', points: 1,
        source: 'DIC Matura — English Language (August)',
        text: 'Rewrite in the passive voice: "Scientists are currently testing a new renewable battery."',
        options: [
          'A new renewable battery is currently tested by scientists.',
          'A new renewable battery is currently being tested by scientists.',
          'A new renewable battery was currently being tested by scientists.',
          'A new renewable battery has currently been tested by scientists.'
        ],
        correct: 1,
        explanation: 'Present Continuous Active ("are testing") transforms into Present Continuous Passive ("is being tested").'
      },
      {
        id: 'en_q4', subjectId: 'en', topicId: 'en_read', type: 'single', points: 1,
        source: 'DIC Matura — English Language (June)',
        text: 'The organizers had to _______ the outdoor concert until next Friday due to severe thunderstorms.',
        options: ['put off', 'call off', 'take after', 'look into'],
        correct: 0,
        explanation: '"Put off" means to postpone to a later date ("until next Friday"), whereas "call off" means to cancel permanently.'
      },
      {
        id: 'en_q5', subjectId: 'en', topicId: 'en_write', type: 'single', points: 1,
        source: 'DIC Matura — English Language (June)',
        text: '_______ having very little prior experience, Elena delivered an outstanding presentation at the conference.',
        options: ['Although', 'Despite', 'However', 'Whereas'],
        correct: 1,
        explanation: '"Despite" is followed directly by a noun phrase or gerund ("having"), whereas "Although" requires a full subject + verb clause.'
      },
      {
        id: 'en_q6', subjectId: 'en', topicId: 'en_gram', type: 'single', points: 1,
        source: 'DIC Matura — English Language (August)',
        text: 'The lights in the laboratory are completely off and the door is locked. Everyone _______ home already.',
        options: ['must have gone', 'can’t have gone', 'should go', 'must be going'],
        correct: 0,
        explanation: '"Must have + past participle" expresses a logical deduction about a completed past action based on present evidence.'
      },
      {
        id: 'en_q7', subjectId: 'en', topicId: 'en_read', type: 'multi', points: 2,
        source: 'DIC Matura — English Language (June)',
        text: 'Which TWO nouns naturally collocate with the verb "DO" rather than "MAKE"?',
        options: ['research', 'an effort', 'damage', 'a decision'],
        correct: [0, 2],
        explanation: 'Standard English collocations: "do research" and "do damage", whereas we say "make an effort" and "make a decision".'
      },
      {
        id: 'en_q8', subjectId: 'en', topicId: 'en_read', type: 'fill', points: 2,
        source: 'DIC Matura — English Language (June)',
        text: 'Complete the sentence with the correct form of the word in brackets: "The sudden _______ (APPEAR) of the rare bird surprised all the researchers."',
        correctText: 'appearance',
        explanation: 'After the definite article and adjective ("The sudden"), a noun is required: appear → appearance.'
      },
      {
        id: 'en_q9', subjectId: 'en', topicId: 'en_gram', type: 'single', points: 1,
        source: 'DIC Matura — English Language (August)',
        text: 'I wish I _______ so much time scrolling on my phone yesterday evening instead of revising.',
        options: ['didn’t waste', 'hadn’t wasted', 'wouldn’t waste', 'haven’t wasted'],
        correct: 1,
        explanation: '"Wish + Past Perfect" ("hadn’t wasted") expresses regret about a specific action in the past ("yesterday evening").'
      },
      {
        id: 'en_q10', subjectId: 'en', topicId: 'en_gram', type: 'single', points: 1,
        source: 'DIC Matura — English Language (June)',
        text: 'She asked me where _______ the previous summer.',
        options: ['had I travelled', 'I had travelled', 'did I travel', 'I have travelled'],
        correct: 1,
        explanation: 'Reported questions use statement word order (subject + verb) without auxiliary inversion, and shift Past Simple to Past Perfect.'
      },

      // ==================== MATHEMATICS (math) ====================
      {
        id: 'math_q1', subjectId: 'math', topicId: 'math_alg', type: 'single', points: 1,
        source: 'ДИЦ Матура — Математика (Јуни)',
        text: L(
          'Ако x₁ и x₂ се решенија на квадратната равенка 2x² − 7x + 3 = 0, колку изнесува вредноста на изразот x₁² + x₂²?',
          'Nëse x₁ dhe x₂ janë zgjidhjet e ekuacionit 2x² − 7x + 3 = 0, sa është vlera e shprehjes x₁² + x₂²?',
          '2x² − 7x + 3 = 0 denkleminin kökleri x₁ ve x₂ ise, x₁² + x₂² ifadesinin değeri kaçtır?',
          'If x₁ and x₂ are the roots of 2x² − 7x + 3 = 0, what is the value of x₁² + x₂²?'
        ),
        options: [L('37 / 4', '37 / 4', '37 / 4', '37 / 4'), L('49 / 4', '49 / 4', '49 / 4', '49 / 4'), L('25 / 4', '25 / 4', '25 / 4', '25 / 4'), L('13 / 2', '13 / 2', '13 / 2', '13 / 2')],
        correct: 0,
        explanation: L(
          'Според Виетовите формули: x₁ + x₂ = 7/2 и x₁ · x₂ = 3/2.\nТогаш: x₁² + x₂² = (x₁ + x₂)² − 2x₁x₂ = (7/2)² − 2·(3/2) = 49/4 − 3 = 49/4 − 12/4 = 37/4.',
          'Sipas formulave të Vietës: x₁ + x₂ = 7/2 dhe x₁ · x₂ = 3/2. Pra x₁² + x₂² = 49/4 − 3 = 37/4.',
          'Vieta formüllerine göre: x₁ + x₂ = 7/2 ve x₁ · x₂ = 3/2. Buradan x₁² + x₂² = 49/4 − 3 = 37/4.',
          'By Vieta’s formulas: x₁ + x₂ = 7/2 and x₁ · x₂ = 3/2. Thus x₁² + x₂² = (7/2)² − 2(3/2) = 49/4 − 3 = 37/4.'
        )
      },
      {
        id: 'math_q2', subjectId: 'math', topicId: 'math_alg', type: 'single', points: 1,
        source: 'ДИЦ Матура — Математика (Јуни)',
        text: L(
          'Кое е решението на логаритамската равенка log₂(x − 1) + log₂(x + 1) = 3?',
          'Cila është zgjidhja e ekuacionit logaritmik log₂(x − 1) + log₂(x + 1) = 3?',
          'log₂(x − 1) + log₂(x + 1) = 3 logaritmik denkleminin çözümü nedir?',
          'What is the solution to the logarithmic equation log₂(x − 1) + log₂(x + 1) = 3?'
        ),
        options: [L('x = 3', 'x = 3', 'x = 3', 'x = 3'), L('x = ±3', 'x = ±3', 'x = ±3', 'x = ±3'), L('x = 9', 'x = 9', 'x = 9', 'x = 9'), L('x = √7', 'x = √7', 'x = √7', 'x = √7')],
        correct: 0,
        explanation: L(
          'Дефинициона област: x − 1 > 0 и x + 1 > 0 ⇒ x > 1.\nlog₂[(x − 1)(x + 1)] = 3 ⇒ x² − 1 = 2³ = 8 ⇒ x² = 9 ⇒ x = 3 (бидејќи x = −3 не припаѓа на x > 1).',
          'Fusha e përkufizimit: x > 1. x² − 1 = 8 ⇒ x² = 9 ⇒ x = 3.',
          'Tanım kümesi: x > 1. x² − 1 = 8 ⇒ x² = 9 ⇒ x = 3.',
          'Domain: x > 1. log₂(x² − 1) = 3 ⇒ x² − 1 = 8 ⇒ x = 3 (rejecting x = −3).'
        )
      },
      {
        id: 'math_q3', subjectId: 'math', topicId: 'math_alg', type: 'single', points: 1,
        source: 'ДИЦ Матура — Математика (Август)',
        text: L(
          'Во аритметичка прогресија првиот член е a₁ = 4, а петтиот член е a₅ = 16. Колку изнесува збирот на првите 10 члена (S₁₀)?',
          'Në një progresion aritmetik kufiza e parë është a₁ = 4 dhe e pesta a₅ = 16. Sa është shuma e 10 kufizave të para (S₁₀)?',
          'Bir aritmetik dizide ilk terim a₁ = 4 ve beşinci terim a₅ = 16 ise, ilk 10 terimin toplamı (S₁₀) kaçtır?',
          'In an arithmetic progression, a₁ = 4 and a₅ = 16. What is the sum of the first 10 terms (S₁₀)?'
        ),
        options: [L('175', '175', '175', '175'), L('160', '160', '160', '160'), L('190', '190', '190', '190'), L('155', '155', '155', '155')],
        correct: 0,
        explanation: L(
          'a₅ = a₁ + 4d ⇒ 16 = 4 + 4d ⇒ d = 3.\na₁₀ = 4 + 9·3 = 31.\nS₁₀ = (10 / 2) · (a₁ + a₁₀) = 5 · (4 + 31) = 5 · 35 = 175.',
          'a₅ = a₁ + 4d ⇒ d = 3. a₁₀ = 31. S₁₀ = 5 · (4 + 31) = 175.',
          'a₅ = a₁ + 4d ⇒ d = 3. a₁₀ = 31. S₁₀ = 5 · (4 + 31) = 175.',
          'a₅ = a₁ + 4d ⇒ d = 3. a₁₀ = 31. S₁₀ = 5 · (4 + 31) = 175.'
        )
      },
      {
        id: 'math_q4', subjectId: 'math', topicId: 'math_geo', type: 'single', points: 1,
        source: 'ДИЦ Матура — Математика (Јуни)',
        text: L(
          'Ако sin α = 3/5 и α ∈ (π/2, π), колку изнесува cos α?',
          'Nëse sin α = 3/5 dhe α ∈ (π/2, π), sa është cos α?',
          'sin α = 3/5 ve α ∈ (π/2, π) ise, cos α değeri kaçtır?',
          'If sin α = 3/5 and α ∈ (π/2, π), what is cos α?'
        ),
        options: [L('−4 / 5', '−4 / 5', '−4 / 5', '−4 / 5'), L('4 / 5', '4 / 5', '4 / 5', '4 / 5'), L('−3 / 4', '−3 / 4', '−3 / 4', '−3 / 4'), L('3 / 4', '3 / 4', '3 / 4', '3 / 4')],
        correct: 0,
        explanation: L(
          'Од sin²α + cos²α = 1 добиваме cos²α = 1 − 9/25 = 16/25.\nБидејќи аголот α е во II квадрант (π/2 < α < π), косинусот е негативен: cos α = −4/5.',
          'cos²α = 1 − 9/25 = 16/25. Në kuadrantin II kosinusi është negativ: cos α = −4/5.',
          'cos²α = 1 − 9/25 = 16/25. II. bölgede kosinüs negatiftir: cos α = −4/5.',
          'cos²α = 1 − 9/25 = 16/25. Since α lies in Quadrant II, cos α is negative: cos α = −4/5.'
        )
      },
      {
        id: 'math_q5', subjectId: 'math', topicId: 'math_geo', type: 'single', points: 1,
        source: 'ДИЦ Матура — Математика (Август)',
        text: L(
          'Колку изнесува радиусот на кружницата зададена со равенката x² + y² − 6x + 4y − 12 = 0?',
          'Sa është rrezja e rrethit me ekuacion x² + y² − 6x + 4y − 12 = 0?',
          'x² + y² − 6x + 4y − 12 = 0 denklemiyle verilen çemberin yarıçapı kaçtır?',
          'What is the radius of the circle given by x² + y² − 6x + 4y − 12 = 0?'
        ),
        options: [L('r = 5', 'r = 5', 'r = 5', 'r = 5'), L('r = 25', 'r = 25', 'r = 25', 'r = 25'), L('r = √12', 'r = √12', 'r = √12', 'r = √12'), L('r = 4', 'r = 4', 'r = 4', 'r = 4')],
        correct: 0,
        explanation: L(
          'Дополнуваме до полн квадрат: (x − 3)² − 9 + (y + 2)² − 4 − 12 = 0 ⇒ (x − 3)² + (y + 2)² = 25.\nОттука r² = 25, па r = 5.',
          '(x − 3)² + (y + 2)² = 25 ⇒ r = 5.',
          '(x − 3)² + (y + 2)² = 25 ⇒ r = 5.',
          'Completing the square: (x − 3)² + (y + 2)² = 25 ⇒ r = 5.'
        )
      },
      {
        id: 'math_q6', subjectId: 'math', topicId: 'math_calc', type: 'multi', points: 2,
        source: 'ДИЦ Матура — Математика (Јуни)',
        text: L(
          'Дадена е функцијата f(x) = x³ − 3x + 2. Кои ДВЕ тврдења се точни?',
          'Jepet funksioni f(x) = x³ − 3x + 2. Cilat DY pohime janë të sakta?',
          'f(x) = x³ − 3x + 2 fonksiyonu veriliyor. Hangi İKİ ifade doğrudur?',
          'Given f(x) = x³ − 3x + 2, which TWO statements are true?'
        ),
        options: [
          L('Локален максимум има за x = −1', 'Ka maksimum lokal për x = −1', 'x = −1 noktasında yerel maksimumu vardır', 'It has a local maximum at x = −1'),
          L('Локален минимум има за x = −1', 'Ka minimum lokal për x = −1', 'x = −1 noktasında yerel minimumu vardır', 'It has a local minimum at x = −1'),
          L('Вредноста на локалниот минимум е f(1) = 0', 'Vlera e minimumit lokal është f(1) = 0', 'Yerel minimum değeri f(1) = 0’dır', 'The local minimum value is f(1) = 0'),
          L('Првиот извод е f\'(x) = 3x² + 3', 'Derivati i parë është f\'(x) = 3x² + 3', 'Birinci türevi f\'(x) = 3x² + 3’tür', 'The first derivative is f\'(x) = 3x² + 3')
        ],
        correct: [0, 2],
        explanation: L(
          'f\'(x) = 3x² − 3 = 0 ⇒ x = ±1. За x = −1, f\'\'(−1) = −6 < 0 (локален максимум); за x = 1, f\'\'(1) = 6 > 0 (локален минимум) и f(1) = 1 − 3 + 2 = 0.',
          'f\'(x) = 3x² − 3 = 0 ⇒ x = ±1. Maksimum lokal në x = −1; minimum lokal në x = 1 me vlerë f(1) = 0.',
          'f\'(x) = 3x² − 3 = 0 ⇒ x = ±1. x = −1’de yerel maksimum; x = 1’de yerel minimum ve f(1) = 0.',
          'f\'(x) = 3x² − 3 = 0 ⇒ x = ±1. Local max at x = −1; local min at x = 1 with f(1) = 0.'
        )
      },
      {
        id: 'math_q7', subjectId: 'math', topicId: 'math_calc', type: 'fill', points: 2,
        source: 'ДИЦ Матура — Математика (Јуни)',
        text: L(
          'Од група од 6 ученици треба да се избере комисија од 3 ученици. На колку различни начини може да се направи тој избор? (Внеси цел број)',
          'Nga një grup prej 6 nxënësish duhet të zgjidhet një komision prej 3 nxënësish. Në sa mënyra të ndryshme mund të bëhet kjo zgjedhje?',
          '6 öğrenciden oluşan bir gruptan 3 kişilik bir komisyon kaç farklı şekilde seçilebilir?',
          'How many ways can a committee of 3 students be chosen from a group of 6 students? (Enter an integer)'
        ),
        correctText: '20',
        explanation: L(
          'Бидејќи редоследот не е важен, користиме комбинации: C(6, 3) = 6! / (3! · 3!) = (6 · 5 · 4) / 6 = 20.',
          'C(6, 3) = (6 · 5 · 4) / 6 = 20.',
          'C(6, 3) = (6 · 5 · 4) / 6 = 20.',
          'Using combinations: C(6, 3) = 6! / (3! · 3!) = 20.'
        )
      },
      {
        id: 'math_q8', subjectId: 'math', topicId: 'math_alg', type: 'fill', points: 2,
        source: 'ДИЦ Матура — Математика (Август)',
        text: L(
          'Пресметај го граничниот израз: lim (x → 2) (x² − 4) / (x − 2)',
          'Llogarit limitin: lim (x → 2) (x² − 4) / (x − 2)',
          'lim (x → 2) (x² − 4) / (x − 2) limitini hesaplayınız:',
          'Evaluate the limit: lim (x → 2) (x² − 4) / (x − 2)'
        ),
        correctText: '4',
        explanation: L(
          'Разложуваме разлика на квадрати: (x² − 4) / (x − 2) = (x − 2)(x + 2) / (x − 2) = x + 2. За x → 2 вредноста е 2 + 2 = 4.',
          '(x − 2)(x + 2) / (x − 2) = x + 2 → 4.',
          '(x − 2)(x + 2) / (x − 2) = x + 2 → 4.',
          'Factoring numerator: (x − 2)(x + 2)/(x − 2) = x + 2 → 4 as x → 2.'
        )
      }
    ];

    /*************************************************************************
     * 4. STATE, STORAGE & DEMO PROFILE
     *************************************************************************/
    const STORAGE_KEY = 'maturko_state_v2';

    function createDemoProfile() {
      return {
        type: 'demo',
        name: 'Марко Петровски',
        email: 'marko.petrovski@student.mk',
        completedTopics: ['mk_t1', 'mk_t2', 'mk_t4', 'en_t1', 'en_t3', 'math_t1', 'math_t2'],
        savedTests: [
          {
            id: 'demo_test_1',
            subjectId: 'mk',
            title: 'Македонски — Литература и граматика',
            date: '2026-05-10',
            score: 5,
            maxScore: 6,
            questionIds: ['mk_q1', 'mk_q2', 'mk_q4', 'mk_q6', 'mk_q9'],
            answers: { mk_q1: 1, mk_q2: 0, mk_q4: [0, 2], mk_q6: 0, mk_q9: 1 }
          }
        ],
        savedEssays: [
          {
            id: 'demo_essay_1',
            subjectId: 'mk',
            title: 'Носталгијата во Т\'га за југ',
            prompt: ESSAY_OUTLINES.mk[0].prompt,
            date: '2026-05-11',
            text: '    Македонската романтичарска поезија во деветнаесеттиот век длабоко го одразува копнежот по слобода и родната грутка, а најискрен израз на тоа чувство наоѓаме кај Константин Миладинов. Живеејќи далеку од својата татковина во студената Москва, поетот ја претвора сопствената болка во универзален поетски крик за топлината на домот и убавината на родниот крај.\n    Во антологиската песна „Т\'га за југ“ поетот гради силен контраст помеѓу мрачната туѓина и сончевиот македонски пејзаж. Додека во Москва владеат студот, мразот и осаменоста, во неговите сеќавања Охрид и Струга блескаат со светлина, бистри води и ведра природа. Желбата да добие орлови крилја не претставува само обичен физички порив за бегство, туку длабока духовна потреба да се врати таму каде што припаѓа неговата душа. Преку едноставниот, но емотивно набиен народен израз, Миладинов успева личната носталгија да ја воздигне на ниво на колективно чувство на сите печалбари и прогонети дејци. Слична духовна врска со колективната меморија подоцна продолжува и Блаже Конески, кој преку симболот на везилката и ритамот на тешкото оро ја потврдува истрајноста на македонскиот човек низ вековите. Кај двајцата поети татковината не е само географски поим, туку жив извор на идентитет, јазик и човечко достоинство без кое поединецот се чувствува изгубен во светот.\n    На крајот, поезијата на Миладинов и Конески докажува дека љубовта кон родниот крај и мајчиниот збор ја надминува секоја просторна и временска оддалеченост, останувајќи траен патоказ за секоја нова генерација.'
          }
        ],
        savedSimulations: []
      };
    }

    function loadInitialState() {
      try {
        const raw = localStorage.getItem(STORAGE_KEY);
        if (raw) {
          const parsed = JSON.parse(raw);
          return {
            uiLang: parsed.uiLang || 'mk',
            view: 'landing',
            selectedSubjectId: null,
            activeTab: 'theory',
            account: parsed.account || createDemoProfile(),
            modal: null,
            theoryFilter: 'all',
            activeTopicId: null,
            testConfig: { count: 8, topicMode: 'all', selectedTopics: [] },
            testSession: null,
            essayDraft: { subjectId: 'mk', promptIdx: 0, title: '', text: '', feedback: null },
            simSession: null,
            savedSubTab: 'tests',
            printConfig: { includeOmr: true, includeEssay: true }
          };
        }
      } catch (e) {}
      return {
        uiLang: 'mk',
        view: 'landing',
        selectedSubjectId: null,
        activeTab: 'theory',
        account: createDemoProfile(),
        modal: null,
        theoryFilter: 'all',
        activeTopicId: null,
        testConfig: { count: 8, topicMode: 'all', selectedTopics: [] },
        testSession: null,
        essayDraft: { subjectId: 'mk', promptIdx: 0, title: '', text: '', feedback: null },
        simSession: null,
        savedSubTab: 'tests',
        printConfig: { includeOmr: true, includeEssay: true }
      };
    }

    let state = loadInitialState();
    let simTimerInterval = null;

    function persistState() {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify({
          uiLang: state.uiLang,
          account: state.account
        }));
      } catch (e) {}
    }

    function showToast(msg) {
      const root = document.getElementById('toast-root');
      const el = document.createElement('div');
      el.className = 'bg-ink text-cream px-4 py-2.5 rounded-lg shadow-lg text-sm font-medium transition-opacity duration-300';
      el.textContent = msg;
      root.appendChild(el);
      setTimeout(() => {
        el.style.opacity = '0';
        setTimeout(() => el.remove(), 300);
      }, 2200);
    }

    function isGuest() {
      return !state.account || state.account.type === 'guest';
    }

    function getSubject(id) {
      return SUBJECTS.find(s => s.id === id) || SUBJECTS[0];
    }

    function getLocalizedText(field, subjectId) {
      if (typeof field === 'string') return field;
      if (!field) return '';
      if (subjectId === 'mk') return field.mk || field[state.uiLang] || '';
      if (subjectId === 'sq') return field.sq || field[state.uiLang] || '';
      if (subjectId === 'tr') return field.tr || field[state.uiLang] || '';
      if (subjectId === 'en') return field.en || field[state.uiLang] || '';
      return field[state.uiLang] || field.mk || '';
    }

    function escapeHtml(str) {
      if (str === null || str === undefined) return '';
      return String(str)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
    }

    /*************************************************************************
     * 5. GRADING, QUIZ NAVIGATION STATUS & ESSAY ANALYSIS
     *************************************************************************/
    function gradeQuestion(q, userAns) {
      if (userAns === undefined || userAns === null || userAns === '' || (Array.isArray(userAns) && userAns.length === 0)) {
        return { earned: 0, max: q.points, status: 'wrong', answered: false };
      }
      if (q.type === 'single') {
        const ok = Number(userAns) === Number(q.correct);
        return { earned: ok ? q.points : 0, max: q.points, status: ok ? 'correct' : 'wrong', answered: true };
      }
      if (q.type === 'multi') {
        const selected = Array.isArray(userAns) ? userAns.map(Number) : [];
        const correctSet = new Set(q.correct.map(Number));
        let hits = 0;
        let wrongPicks = 0;
        selected.forEach(idx => {
          if (correctSet.has(idx)) hits++;
          else wrongPicks++;
        });
        const net = Math.max(0, hits - wrongPicks);
        const earned = Math.min(q.points, net);
        let status = 'wrong';
        if (earned === q.points && wrongPicks === 0) status = 'correct';
        else if (earned > 0 || hits > 0) status = 'partial';
        return { earned, max: q.points, status, answered: true };
      }
      if (q.type === 'fill') {
        const cleanUser = String(userAns).trim().toLowerCase().replace(/\s+/g, ' ');
        const cleanCorr = String(q.correctText).trim().toLowerCase().replace(/\s+/g, ' ');
        const ok = cleanUser === cleanCorr;
        return { earned: ok ? q.points : 0, max: q.points, status: ok ? 'correct' : 'wrong', answered: true };
      }
      return { earned: 0, max: q.points, status: 'wrong', answered: false };
    }

    function gradeSession(questionIds, answers) {
      let score = 0;
      let maxScore = 0;
      const details = questionIds.map(id => {
        const q = QUESTIONS.find(item => item.id === id);
        const res = gradeQuestion(q, answers[id]);
        score += res.earned;
        maxScore += res.max;
        return { question: q, userAns: answers[id], ...res };
      });
      return { score, maxScore, details };
    }

    function calculateDicGrade(pct) {
      if (pct >= 86) return { grade: 5, percentile: Math.min(99, Math.round(86 + (pct - 86) * 0.9)) };
      if (pct >= 71) return { grade: 4, percentile: Math.round(68 + (pct - 71) * 1.1) };
      if (pct >= 56) return { grade: 3, percentile: Math.round(45 + (pct - 56) * 1.4) };
      if (pct >= 40) return { grade: 2, percentile: Math.round(22 + (pct - 40) * 1.3) };
      return { grade: 1, percentile: Math.max(5, Math.round(pct * 0.5)) };
    }

    function countWords(text) {
      const trimmed = (text || '').trim();
      if (!trimmed) return 0;
      return trimmed.split(/\s+/).filter(Boolean).length;
    }

    function analyzeEssay(text) {
      const totalWords = countWords(text);
      const rawLines = (text || '').split(/\r?\n/).filter(l => l.trim().length > 0);
      const parts = [];
      let current = [];

      rawLines.forEach((line, idx) => {
        const hasIndent = /^(\t| {2,})/.test(line);
        if (idx === 0) {
          current.push(line.trim());
        } else if (hasIndent) {
          parts.push(current.join(' '));
          current = [line.trim()];
        } else {
          current.push(line.trim());
        }
      });
      if (current.length > 0) parts.push(current.join(' '));

      const partCounts = parts.map(p => countWords(p));
      const introWords = partCounts[0] || 0;
      const bodyWords = partCounts.length >= 3
        ? partCounts.slice(1, partCounts.length - 1).reduce((a, b) => a + b, 0)
        : (partCounts[1] || 0);
      const conclWords = partCounts.length >= 3 ? partCounts[partCounts.length - 1] : 0;

      const safeTotal = Math.max(1, totalWords);
      const introPct = Math.round((introWords / safeTotal) * 100);
      const bodyPct = Math.round((bodyWords / safeTotal) * 100);
      const conclPct = Math.round((conclWords / safeTotal) * 100);

      return {
        totalWords,
        partsCount: parts.length,
        wordRangeOk: totalWords >= 300 && totalWords <= 400,
        partsOk: parts.length === 3,
        intro: { words: introWords, pct: introPct, ok: introPct >= 18 && introPct <= 32 },
        body: { words: bodyWords, pct: bodyPct, ok: bodyPct >= 55 && bodyPct <= 72 },
        conclusion: { words: conclWords, pct: conclPct, ok: conclPct >= 8 && conclPct <= 22 }
      };
    }

    /*************************************************************************
     * 6. SHUFFLE WITHOUT REPEATS POOL FOR PRACTICE TEST & SIMULATION
     *************************************************************************/
    function buildQuestionSet(subjectId, count, topicIds = null) {
      let pool = QUESTIONS.filter(q => q.subjectId === subjectId);
      if (topicIds && topicIds.length > 0) {
        pool = pool.filter(q => topicIds.includes(q.topicId));
      }
      if (pool.length === 0) return [];
      const shuffled = [...pool].sort(() => Math.random() - 0.5);
      // Use unique questions up to pool length without repeating any question
      return shuffled.slice(0, Math.min(count, shuffled.length)).map(q => q.id);
    }

    /*************************************************************************
     * 7. RENDERING: HEADER & LANDING
     *************************************************************************/
    function renderHeader() {
      const langs = [
        { code: 'mk', label: 'МК' },
        { code: 'sq', label: 'SQ' },
        { code: 'tr', label: 'TR' },
        { code: 'en', label: 'EN' }
      ];
      const acctLabel = isGuest() ? t('guestBadge') : escapeHtml(state.account.name);

      return `
        <header class="sticky top-0 z-30 bg-cream/95 backdrop-blur border-b border-rule/80">
          <div class="max-w-5xl mx-auto px-4 sm:px-6 h-14 flex items-center justify-between gap-3">
            <button onclick="navigateLanding()" class="flex items-baseline gap-2.5 text-left group focus:outline-none">
              <span class="font-display-cafe font-black text-xl tracking-tight text-sageDark group-hover:text-ink transition-colors">${t('appName')}</span>
              <span class="hidden sm:inline text-xs uppercase tracking-widest text-inkSoft font-medium">${t('appTagline')}</span>
            </button>

            <div class="flex items-center gap-2 sm:gap-3">
              <div class="inline-flex items-center bg-creamSoft border border-rule rounded-md p-0.5 text-xs font-semibold">
                ${langs.map(l => `
                  <button onclick="setUiLang('${l.code}')"
                    class="px-2 py-1 rounded transition-colors ${state.uiLang === l.code ? 'bg-sage text-cream' : 'text-inkSoft hover:text-ink'}">
                    ${l.label}
                  </button>
                `).join('')}
              </div>

              <button onclick="openAccountModal()"
                class="inline-flex items-center gap-2 px-3 py-1.5 rounded-md border border-rule bg-creamSoft hover:border-sage text-xs font-medium text-ink transition-colors">
                <span class="w-2 h-2 rounded-full ${isGuest() ? 'bg-rule' : 'bg-sage'}"></span>
                <span class="max-w-[130px] truncate">${acctLabel}</span>
              </button>
            </div>
          </div>
        </header>
      `;
    }

    function renderLanding() {
      const totalTopics = TOPICS.length;
      const doneTopics = isGuest() ? 0 : (state.account.completedTopics || []).length;
      const motherSubjects = SUBJECTS.filter(s => s.group === 'mother');
      const electiveSubjects = SUBJECTS.filter(s => s.group === 'elective');

      const renderSubjectCard = (subj) => {
        const subjTopics = TOPICS.filter(tp => tp.subjectId === subj.id);
        const subjDone = isGuest() ? 0 : subjTopics.filter(tp => state.account.completedTopics.includes(tp.id)).length;
        const pct = subjTopics.length ? Math.round((subjDone / subjTopics.length) * 100) : 0;

        return `
          <button onclick="openSubject('${subj.id}')"
            class="group text-left bg-creamSoft border border-rule hover:border-sage rounded-xl p-5 transition-all flex flex-col justify-between gap-4">
            <div>
              <div class="flex items-center justify-between gap-2 mb-1.5">
                <span class="text-xs font-semibold uppercase tracking-wider text-sageMuted">${subj.id.toUpperCase()}</span>
                ${!isGuest() ? `<span class="text-xs font-medium text-inkSoft">${t('completedTopicsText', { done: subjDone, total: subjTopics.length })}</span>` : ''}
              </div>
              <h3 class="font-editorial font-bold text-lg text-ink group-hover:text-sageDark transition-colors">
                ${escapeHtml(subj.names[state.uiLang] || subj.names.mk)}
              </h3>
            </div>
            ${!isGuest() ? `
              <div class="w-full bg-cream h-1.5 rounded-full overflow-hidden border border-rule/50">
                <div class="bg-sage h-full transition-all duration-300" style="width: ${pct}%"></div>
              </div>
            ` : `<div class="text-xs text-inkSoft">${subjTopics.length} ${state.uiLang === 'en' ? 'topics' : state.uiLang === 'sq' ? 'tema' : state.uiLang === 'tr' ? 'konu' : 'теми'} →</div>`}
          </button>
        `;
      };

      return `
        <main class="flex-1 max-w-5xl w-full mx-auto px-4 sm:px-6 py-10 sm:py-14">
          <section class="max-w-2xl mb-12">
            <h1 class="font-display-cafe font-black text-4xl sm:text-5xl text-sageDark mb-3">${t('heroTitle')}</h1>
            <p class="text-lg text-inkSoft leading-relaxed mb-5">${t('heroSubtitle')}</p>
            ${!isGuest() ? `
              <div class="inline-flex items-center gap-2.5 px-3.5 py-2 rounded-lg bg-creamSoft border border-rule text-sm text-ink mb-6">
                <span class="w-2 h-2 rounded-full bg-sage"></span>
                <span>${t('totalMasteryLine', { done: doneTopics, total: totalTopics })}</span>
              </div>
            ` : ''}
            <div>
              <a href="#subjects-grid"
                class="inline-flex items-center gap-2 px-5 py-2.5 rounded-lg bg-sage hover:bg-sageDark text-cream text-sm font-semibold transition-colors">
                ${t('heroCta')} ↓
              </a>
            </div>
          </section>

          <section id="subjects-grid" class="space-y-9 scroll-mt-20">
            <div>
              <h2 class="text-xs font-bold uppercase tracking-widest text-inkSoft mb-3.5 pb-2 border-b border-rule/80">
                ${t('motherTongueGroup')}
              </h2>
              <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
                ${motherSubjects.map(renderSubjectCard).join('')}
              </div>
            </div>

            <div>
              <h2 class="text-xs font-bold uppercase tracking-widest text-inkSoft mb-3.5 pb-2 border-b border-rule/80">
                ${t('electiveGroup')}
              </h2>
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                ${electiveSubjects.map(renderSubjectCard).join('')}
              </div>
            </div>
          </section>
        </main>
      `;
    }

    /*************************************************************************
     * 8. RENDERING: SUBJECT WORKSPACE & TABS
     *************************************************************************/
    function renderGuestGate() {
      return `
        <div class="bg-creamSoft border border-rule rounded-xl p-8 text-center max-w-md mx-auto my-8">
          <p class="font-editorial text-lg text-ink mb-4">${t('guestLockMsg')}</p>
          <button onclick="openAccountModal()"
            class="px-5 py-2.5 rounded-lg bg-sage hover:bg-sageDark text-cream text-sm font-semibold transition-colors">
            ${t('signInBtn')}
          </button>
        </div>
      `;
    }

    function renderSubjectWorkspace() {
      const subj = getSubject(state.selectedSubjectId);
      const isFocusMode = (state.activeTab === 'test' && state.testSession && state.testSession.phase === 'active') ||
                          (state.activeTab === 'simulation' && state.simSession && state.simSession.phase === 'active');

      const tabs = subj.isMath
        ? [
            { id: 'theory', label: t('tabTheoryMath') },
            { id: 'test', label: t('tabTest') },
            { id: 'simulation', label: t('tabSimMath') },
            { id: 'saved', label: t('tabSavedMath') }
          ]
        : [
            { id: 'theory', label: t('tabTheory') },
            { id: 'test', label: t('tabTest') },
            { id: 'essay', label: t('tabEssay') },
            { id: 'simulation', label: t('tabSimLang') },
            { id: 'saved', label: t('tabSavedLang') }
          ];

      let tabBody = '';
      if (state.activeTab === 'theory') tabBody = renderTheoryTab(subj);
      else if (state.activeTab === 'test') tabBody = renderTestTab(subj);
      else if (state.activeTab === 'essay' && !subj.isMath) tabBody = renderEssayTab(subj);
      else if (state.activeTab === 'simulation') tabBody = renderSimulationTab(subj);
      else if (state.activeTab === 'saved') tabBody = renderSavedTab(subj);

      const containerMaxW = (state.activeTab === 'simulation' && state.simSession && (state.simSession.phase === 'active' || state.simSession.phase === 'review'))
        ? 'max-w-6xl'
        : 'max-w-5xl';

      return `
        <main class="flex-1 ${containerMaxW} w-full mx-auto px-4 sm:px-6 py-6 sm:py-8">
          ${!isFocusMode ? `
            <div class="mb-6">
              <button onclick="navigateLanding()" class="text-xs font-semibold text-sageDark hover:text-ink mb-2 inline-block">
                ${t('backToSubjects')}
              </button>
              <h1 class="font-display-cafe font-black text-2xl sm:text-3xl text-ink">
                ${escapeHtml(subj.names[state.uiLang] || subj.names.mk)}
              </h1>
            </div>

            <nav class="flex items-center gap-1 overflow-x-auto no-scrollbar border-b border-rule mb-7">
              ${tabs.map(tb => `
                <button onclick="switchTab('${tb.id}')"
                  class="px-3.5 py-2.5 text-xs font-bold tracking-wider whitespace-nowrap border-b-2 transition-colors ${
                    state.activeTab === tb.id
                      ? 'border-sage text-sageDark'
                      : 'border-transparent text-inkSoft hover:text-ink'
                  }">
                  ${tb.label}
                </button>
              `).join('')}
            </nav>
          ` : ''}

          ${tabBody}
        </main>
      `;
    }

    /*************************************************************************
     * 9. TAB 1: THEORY
     *************************************************************************/
    function renderTheoryTab(subj) {
      if (state.activeTopicId) {
        const topic = TOPICS.find(tp => tp.id === state.activeTopicId);
        if (topic) {
          const done = !isGuest() && state.account.completedTopics.includes(topic.id);
          return `
            <div class="max-w-3xl">
              <button onclick="closeTopic()" class="text-xs font-semibold text-sageDark hover:text-ink mb-4 inline-block">
                ${t('backToTopicList')}
              </button>
              <article class="bg-creamSoft border border-rule rounded-xl p-6 sm:p-8">
                <h2 class="font-editorial font-bold text-2xl text-ink mb-5 pb-4 border-b border-rule/80">
                  ${escapeHtml(getLocalizedText(topic.title, subj.id))}
                </h2>
                <div class="prose-maturko space-y-4 text-sm sm:text-base text-ink leading-relaxed">
                  ${getLocalizedText(topic.content, subj.id)}
                </div>
                ${!isGuest() ? `
                  <div class="mt-8 pt-5 border-t border-rule/80 flex items-center justify-between">
                    <button onclick="toggleTopicComplete('${topic.id}')"
                      class="px-4 py-2 rounded-lg text-sm font-semibold transition-colors ${
                        done
                          ? 'bg-sageMist text-sageDark border border-sage/40'
                          : 'bg-sage hover:bg-sageDark text-cream'
                      }">
                      ${done ? t('completedDone') : t('markCompleted')}
                    </button>
                  </div>
                ` : ''}
              </article>
            </div>
          `;
        }
      }

      const subjTopics = TOPICS.filter(tp => tp.subjectId === subj.id);
      return `
        <div>
          ${!isGuest() ? `
            <div class="flex items-center gap-2 mb-6">
              <button onclick="setTheoryFilter('all')"
                class="px-3 py-1.5 rounded-md text-xs font-semibold border transition-colors ${
                  state.theoryFilter === 'all'
                    ? 'bg-sage text-cream border-sage'
                    : 'bg-creamSoft text-inkSoft border-rule hover:text-ink'
                }">
                ${t('filterAllTopics')}
              </button>
              <button onclick="setTheoryFilter('incomplete')"
                class="px-3 py-1.5 rounded-md text-xs font-semibold border transition-colors ${
                  state.theoryFilter === 'incomplete'
                    ? 'bg-sage text-cream border-sage'
                    : 'bg-creamSoft text-inkSoft border-rule hover:text-ink'
                }">
                ${t('filterIncomplete')}
              </button>
            </div>
          ` : ''}

          <div class="space-y-8">
            ${subj.categories.map(cat => {
              let catTopics = subjTopics.filter(tp => tp.categoryId === cat.id);
              if (!isGuest() && state.theoryFilter === 'incomplete') {
                catTopics = catTopics.filter(tp => !state.account.completedTopics.includes(tp.id));
              }
              if (catTopics.length === 0) return '';
              return `
                <div>
                  <h3 class="text-xs font-bold uppercase tracking-widest text-inkSoft mb-3">
                    ${escapeHtml(cat.names[state.uiLang] || cat.names.mk)}
                  </h3>
                  <div class="grid grid-cols-1 sm:grid-cols-2 gap-3.5">
                    ${catTopics.map(tp => {
                      const done = !isGuest() && state.account.completedTopics.includes(tp.id);
                      return `
                        <button onclick="openTopic('${tp.id}')"
                          class="text-left bg-creamSoft border border-rule hover:border-sage rounded-xl p-4 flex items-center justify-between gap-3 transition-colors">
                          <span class="font-editorial font-semibold text-base text-ink">
                            ${escapeHtml(getLocalizedText(tp.title, subj.id))}
                          </span>
                          ${done ? `<span class="shrink-0 text-xs font-bold px-2 py-0.5 rounded bg-sageMist text-sageDark">✓</span>` : `<span class="text-inkSoft text-sm">→</span>`}
                        </button>
                      `;
                    }).join('')}
                  </div>
                </div>
              `;
            }).join('')}
          </div>
        </div>
      `;
    }

    /*************************************************************************
     * 10. TAB 2: PRACTICE TEST
     *************************************************************************/
    function renderTestTab(subj) {
      const sess = state.testSession;

      // Setup Screen
      if (!sess || sess.subjectId !== subj.id) {
        const subjTopics = TOPICS.filter(tp => tp.subjectId === subj.id);
        const maxAvailable = QUESTIONS.filter(q => q.subjectId === subj.id).length;
        const counts = [5, 8, maxAvailable].filter((v, i, a) => a.indexOf(v) === i);

        return `
          <div class="max-w-xl bg-creamSoft border border-rule rounded-xl p-6 sm:p-8">
            <h2 class="font-editorial font-bold text-xl text-ink mb-1.5">${t('testSetupTitle')}</h2>
            <p class="text-sm text-inkSoft mb-6">${t('testSetupDesc')}</p>

            <div class="space-y-5">
              <div>
                <label class="block text-xs font-bold uppercase tracking-wider text-inkSoft mb-2">${t('questionCountLabel')}</label>
                <div class="flex gap-2">
                  ${counts.map(c => `
                    <button onclick="setTestCount(${c})"
                      class="px-4 py-2 rounded-lg text-sm font-semibold border transition-colors ${
                        state.testConfig.count === c
                          ? 'bg-sage text-cream border-sage'
                          : 'bg-cream text-ink border-rule hover:border-sage'
                      }">
                      ${c}
                    </button>
                  `).join('')}
                </div>
              </div>

              <div>
                <label class="block text-xs font-bold uppercase tracking-wider text-inkSoft mb-2">${t('topicSelectionLabel')}</label>
                <div class="flex gap-2 mb-3">
                  <button onclick="setTestTopicMode('all')"
                    class="px-3.5 py-1.5 rounded-lg text-xs font-semibold border transition-colors ${
                      state.testConfig.topicMode === 'all'
                        ? 'bg-sage text-cream border-sage'
                        : 'bg-cream text-ink border-rule'
                    }">
                    ${t('allTopicsOption')}
                  </button>
                  <button onclick="setTestTopicMode('custom')"
                    class="px-3.5 py-1.5 rounded-lg text-xs font-semibold border transition-colors ${
                      state.testConfig.topicMode === 'custom'
                        ? 'bg-sage text-cream border-sage'
                        : 'bg-cream text-ink border-rule'
                    }">
                    ${t('customTopicsOption')}
                  </button>
                </div>

                ${state.testConfig.topicMode === 'custom' ? `
                  <div class="space-y-2 bg-cream p-3.5 rounded-lg border border-rule">
                    ${subjTopics.map(tp => {
                      const checked = state.testConfig.selectedTopics.includes(tp.id);
                      return `
                        <label class="flex items-center gap-2.5 text-sm text-ink cursor-pointer">
                          <input type="checkbox" ${checked ? 'checked' : ''} onchange="toggleTestTopic('${tp.id}')" class="accent-sage w-4 h-4">
                          <span>${escapeHtml(getLocalizedText(tp.title, subj.id))}</span>
                        </label>
                      `;
                    }).join('')}
                  </div>
                ` : ''}
              </div>

              <button onclick="startPracticeTest('${subj.id}')"
                class="w-full py-2.5 rounded-lg bg-sage hover:bg-sageDark text-cream font-semibold text-sm transition-colors">
                ${t('startTestBtn')}
              </button>
            </div>
          </div>
        `;
      }

      // Active Focus Mode
      if (sess.phase === 'active') {
        const idx = sess.currentIndex;
        const qId = sess.questionIds[idx];
        const q = QUESTIONS.find(item => item.id === qId);
        const userAns = sess.answers[qId];

        return `
          <div class="max-w-2xl mx-auto">
            <div class="flex items-center justify-between mb-6 pb-3 border-b border-rule">
              <button onclick="exitPracticeTest()" class="text-xs font-semibold text-inkSoft hover:text-ink">
                ${t('exitFocusBtn')}
              </button>
              <span class="text-xs font-bold tracking-wider text-sageDark">
                ${t('questionOf', { current: idx + 1, total: sess.questionIds.length })}
              </span>
            </div>

            <div class="bg-creamSoft border border-rule rounded-xl p-6 sm:p-7 mb-6">
              ${q.source ? `<div class="text-[11px] font-semibold uppercase tracking-wider text-sageMuted mb-2">${escapeHtml(q.source)}</div>` : ''}
              <p class="font-editorial font-semibold text-lg text-ink leading-relaxed mb-5">
                ${escapeHtml(getLocalizedText(q.text, subj.id))}
              </p>
              ${renderQuestionInput(q, subj, userAns, 'test')}
            </div>

            <div class="flex items-center justify-between gap-3">
              <button onclick="moveTestQuestion(-1)" ${idx === 0 ? 'disabled' : ''}
                class="px-4 py-2 rounded-lg border border-rule bg-creamSoft text-sm font-medium text-ink disabled:opacity-40">
                ${t('prevQuestion')}
              </button>

              ${idx < sess.questionIds.length - 1 ? `
                <button onclick="moveTestQuestion(1)"
                  class="px-5 py-2 rounded-lg bg-sage hover:bg-sageDark text-cream text-sm font-semibold">
                  ${t('nextQuestion')}
                </button>
              ` : `
                <button onclick="finishPracticeTest()"
                  class="px-5 py-2 rounded-lg bg-sageDark hover:bg-ink text-cream text-sm font-semibold">
                  ${t('finishTestBtn')}
                </button>
              `}
            </div>
          </div>
        `;
      }

      // Review Mode
      const graded = gradeSession(sess.questionIds, sess.answers);
      const visibleItems = sess.onlyIncorrect
        ? graded.details.filter(d => d.status !== 'correct')
        : graded.details;

      return `
        <div class="max-w-3xl space-y-6">
          <div class="bg-creamSoft border border-rule rounded-xl p-6 flex flex-wrap items-center justify-between gap-4">
            <div>
              <h2 class="font-editorial font-bold text-xl text-ink">${t('testResultsTitle')}</h2>
              <p class="text-sm text-inkSoft mt-1">
                ${t('scoreLabel')}: <strong class="text-ink">${graded.score} / ${graded.maxScore}</strong>
              </p>
            </div>
            <div class="flex flex-wrap items-center gap-2">
              <button onclick="toggleTestOnlyIncorrect()"
                class="px-3.5 py-2 rounded-lg border border-rule bg-cream text-xs font-semibold text-ink hover:border-sage">
                ${sess.onlyIncorrect ? t('allQuestionsBtn') : t('onlyIncorrectBtn')}
              </button>
              ${!isGuest() && !sess.saved ? `
                <button onclick="saveCurrentTest()"
                  class="px-3.5 py-2 rounded-lg bg-sage hover:bg-sageDark text-cream text-xs font-semibold">
                  ${t('saveTestBtn')}
                </button>
              ` : ''}
              <button onclick="resetPracticeTest()"
                class="px-3.5 py-2 rounded-lg border border-rule bg-creamSoft text-xs font-semibold text-ink hover:border-sage">
                ${t('newTestBtn')}
              </button>
            </div>
          </div>

          ${visibleItems.length === 0 ? `
            <div class="bg-creamSoft border border-rule rounded-xl p-6 text-center text-sm text-sageDark font-medium">
              ${t('noIncorrectMsg')}
            </div>
          ` : `
            <div class="space-y-4">
              ${visibleItems.map((item, i) => renderReviewQuestionCard(item, i, subj)).join('')}
            </div>
          `}
        </div>
      `;
    }

    function renderQuestionInput(q, subj, userAns, mode, simIdx = 0) {
      const letters = subj.bubbleLetters;
      if (q.type === 'single') {
        return `
          <div class="space-y-2.5">
            ${q.options.map((opt, idx) => {
              const selected = Number(userAns) === idx && userAns !== undefined && userAns !== '';
              const handler = mode === 'test'
                ? `answerTestSingle('${q.id}', ${idx})`
                : `answerSimSingle('${q.id}', ${idx}, ${simIdx})`;
              return `
                <button onclick="${handler}"
                  class="w-full text-left p-3.5 rounded-lg border transition-colors flex items-start gap-3 ${
                    selected
                      ? 'bg-sageMist/70 border-sage text-ink font-medium'
                      : 'bg-cream border-rule hover:border-sage/70 text-ink'
                  }">
                  <span class="w-6 h-6 rounded-full border flex items-center justify-center text-xs font-bold shrink-0 ${
                    selected ? 'bg-sage text-cream border-sage' : 'border-rule text-inkSoft'
                  }">${letters[idx]}</span>
                  <span class="text-sm leading-snug pt-0.5">${escapeHtml(getLocalizedText(opt, subj.id))}</span>
                </button>
              `;
            }).join('')}
          </div>
        `;
      }

      if (q.type === 'multi') {
        const selectedArr = Array.isArray(userAns) ? userAns.map(Number) : [];
        return `
          <div>
            <p class="text-xs font-semibold text-sageDark mb-2.5">${t('multiSelectHint')}</p>
            <div class="space-y-2.5">
              ${q.options.map((opt, idx) => {
                const selected = selectedArr.includes(idx);
                const handler = mode === 'test'
                  ? `answerTestMulti('${q.id}', ${idx})`
                  : `answerSimMulti('${q.id}', ${idx}, ${simIdx})`;
                return `
                  <button onclick="${handler}"
                    class="w-full text-left p-3.5 rounded-lg border transition-colors flex items-start gap-3 ${
                      selected
                        ? 'bg-sageMist/70 border-sage text-ink font-medium'
                        : 'bg-cream border-rule hover:border-sage/70 text-ink'
                    }">
                    <span class="w-6 h-6 rounded border flex items-center justify-center text-xs font-bold shrink-0 ${
                      selected ? 'bg-sage text-cream border-sage' : 'border-rule text-inkSoft'
                    }">${selected ? '✓' : letters[idx]}</span>
                    <span class="text-sm leading-snug pt-0.5">${escapeHtml(getLocalizedText(opt, subj.id))}</span>
                  </button>
                `;
              }).join('')}
            </div>
          </div>
        `;
      }

      if (q.type === 'fill') {
        const val = userAns || '';
        const handler = mode === 'test'
          ? `answerTestFill('${q.id}', this.value)`
          : `answerSimFill('${q.id}', this.value, ${simIdx})`;
        return `
          <div>
            <input type="text" value="${escapeHtml(val)}" oninput="${handler}"
              placeholder="${t('fillInPlaceholder')}"
              class="w-full px-4 py-2.5 rounded-lg bg-cream border border-rule focus:border-sage focus:outline-none text-sm text-ink" />
          </div>
        `;
      }
      return '';
    }

    function renderReviewQuestionCard(item, displayIdx, subj, anchorId = '') {
      const q = item.question;
      const letters = subj.bubbleLetters;
      const borderColor = item.status === 'correct'
        ? 'border-emerald-600/60'
        : item.status === 'partial'
          ? 'border-amber-500/80'
          : 'border-rose-600/60';

      let userDisplay = t('unansweredLabel');
      let correctDisplay = '';

      if (q.type === 'single') {
        if (item.answered) userDisplay = `${letters[item.userAns]}. ${getLocalizedText(q.options[item.userAns], subj.id)}`;
        correctDisplay = `${letters[q.correct]}. ${getLocalizedText(q.options[q.correct], subj.id)}`;
      } else if (q.type === 'multi') {
        if (item.answered) {
          userDisplay = item.userAns.map(i => `${letters[i]}. ${getLocalizedText(q.options[i], subj.id)}`).join('; ');
        }
        correctDisplay = q.correct.map(i => `${letters[i]}. ${getLocalizedText(q.options[i], subj.id)}`).join('; ');
      } else if (q.type === 'fill') {
        if (item.answered) userDisplay = item.userAns;
        correctDisplay = q.correctText;
      }

      const statusBadge = item.status === 'correct'
        ? `<span class="text-xs font-bold px-2 py-0.5 rounded bg-emerald-100 text-emerald-800">${item.earned}/${item.max}</span>`
        : item.status === 'partial'
          ? `<span class="text-xs font-bold px-2 py-0.5 rounded bg-amber-100 text-amber-800">${item.earned}/${item.max}</span>`
          : `<span class="text-xs font-bold px-2 py-0.5 rounded bg-rose-100 text-rose-800">${item.earned}/${item.max}</span>`;

      return `
        <div ${anchorId ? `id="${anchorId}"` : ''} class="bg-creamSoft border ${borderColor} rounded-xl p-5 scroll-mt-24">
          <div class="flex items-start justify-between gap-3 mb-2">
            <div>
              ${q.source ? `<div class="text-[11px] font-semibold uppercase tracking-wider text-sageMuted mb-1">${escapeHtml(q.source)}</div>` : ''}
              <p class="font-editorial font-semibold text-base text-ink">
                <span class="text-sageDark mr-1.5">${displayIdx + 1}.</span>
                ${escapeHtml(getLocalizedText(q.text, subj.id))}
              </p>
            </div>
            ${statusBadge}
          </div>

          <div class="text-xs space-y-1 mt-3 pt-3 border-t border-rule/60">
            <p><span class="text-inkSoft">${t('yourAnswer')}:</span> <strong class="text-ink">${escapeHtml(userDisplay)}</strong></p>
            ${item.status !== 'correct' ? `<p><span class="text-inkSoft">${t('correctAnswer')}:</span> <strong class="text-emerald-800">${escapeHtml(correctDisplay)}</strong></p>` : ''}
          </div>

          <details class="mt-3 text-xs">
            <summary class="cursor-pointer font-semibold text-sageDark hover:text-ink select-none">
              ${t('viewDerivation')}
            </summary>
            <p class="mt-2 p-3 rounded-lg bg-cream text-ink leading-relaxed whitespace-pre-line border border-rule/70">
              ${escapeHtml(getLocalizedText(q.explanation, subj.id))}
            </p>
          </details>
        </div>
      `;
    }

    /*************************************************************************
     * 11. TAB 3: ESSAY (LANGUAGE SUBJECTS)
     *************************************************************************/
    function renderEssayTab(subj) {
      const outlines = ESSAY_OUTLINES[subj.id] || ESSAY_OUTLINES.mk;
      if (state.essayDraft.subjectId !== subj.id) {
        state.essayDraft = { subjectId: subj.id, promptIdx: 0, title: '', text: '', feedback: null };
      }
      const draft = state.essayDraft;
      const words = countWords(draft.text);
      const liveAnalysis = analyzeEssay(draft.text);

      return `
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
          <div class="lg:col-span-5 space-y-5">
            <div class="bg-creamSoft border border-rule rounded-xl p-5">
              <h3 class="font-editorial font-bold text-base text-ink mb-3">${t('essayGuidelinesTitle')}</h3>
              <ul class="space-y-2 text-xs text-inkSoft leading-relaxed list-disc pl-4">
                <li>${t('essayRuleWords')}</li>
                <li>${t('essayRuleParts')}</li>
                <li>${t('essayRuleRatio')}</li>
              </ul>
            </div>

            <div class="bg-creamSoft border border-rule rounded-xl p-5">
              <h3 class="font-editorial font-bold text-base text-ink mb-3">${t('essayOutlinesTitle')}</h3>
              <div class="space-y-3">
                ${outlines.map((o, idx) => `
                  <details ${idx === 0 ? 'open' : ''} class="border border-rule rounded-lg bg-cream p-3 text-xs">
                    <summary class="font-semibold text-ink cursor-pointer">${escapeHtml(o.prompt)}</summary>
                    <div class="mt-2.5 space-y-1.5 text-inkSoft leading-relaxed">
                      <p>${escapeHtml(o.intro)}</p>
                      <p>${escapeHtml(o.body)}</p>
                      <p>${escapeHtml(o.conclusion)}</p>
                    </div>
                  </details>
                `).join('')}
              </div>
            </div>
          </div>

          <div class="lg:col-span-7 space-y-5">
            <div class="bg-creamSoft border border-rule rounded-xl p-5 sm:p-6">
              <h3 class="font-editorial font-bold text-lg text-ink mb-4">${t('essayEditorTitle')}</h3>

              <div class="space-y-3 mb-4">
                <div>
                  <label class="block text-xs font-bold uppercase tracking-wider text-inkSoft mb-1">${t('essayTopicSelect')}</label>
                  <select onchange="setEssayPromptIdx(this.value)"
                    class="w-full px-3 py-2 rounded-lg bg-cream border border-rule text-xs text-ink">
                    ${outlines.map((o, i) => `
                      <option value="${i}" ${draft.promptIdx === i ? 'selected' : ''}>${escapeHtml(o.prompt)}</option>
                    `).join('')}
                  </select>
                </div>

                ${!isGuest() ? `
                  <input type="text" value="${escapeHtml(draft.title)}" oninput="setEssayTitle(this.value)"
                    placeholder="${t('essayTitleInputPlaceholder')}"
                    class="w-full px-3 py-2 rounded-lg bg-cream border border-rule text-xs text-ink" />
                ` : ''}
              </div>

              <textarea id="essay-editor-textarea"
                onkeydown="handleEssayTabKey(event)"
                oninput="updateEssayText(this.value)"
                rows="12"
                placeholder="${t('essayPlaceholder')}"
                class="w-full px-4 rounded-lg border border-rule focus:border-sage focus:outline-none text-sm text-ink lined-paper font-editorial">${escapeHtml(draft.text)}</textarea>

              <div class="flex flex-wrap items-center justify-between gap-3 mt-3">
                <div class="flex items-center gap-4 text-xs font-semibold">
                  <span class="${words >= 300 && words <= 400 ? 'text-emerald-700' : 'text-inkSoft'}">
                    ${t('wordCountLabel')}: ${words} / 300–400
                  </span>
                  <span class="${liveAnalysis.partsCount === 3 ? 'text-emerald-700' : 'text-inkSoft'}">
                    ${t('partsDetectedLabel')}: ${liveAnalysis.partsCount} / 3
                  </span>
                </div>

                <div class="flex items-center gap-2">
                  <button onclick="runEssayCheck()"
                    class="px-4 py-2 rounded-lg bg-sage hover:bg-sageDark text-cream text-xs font-semibold transition-colors">
                    ${t('checkEssayBtn')}
                  </button>
                  ${!isGuest() ? `
                    <button onclick="saveCurrentEssay()"
                      class="px-4 py-2 rounded-lg border border-rule bg-cream hover:border-sage text-xs font-semibold text-ink">
                      ${t('saveEssayBtn')}
                    </button>
                  ` : ''}
                </div>
              </div>
            </div>

            ${draft.feedback ? renderEssayFeedbackCard(draft.feedback) : ''}
          </div>
        </div>
      `;
    }

    function renderEssayFeedbackCard(fb) {
      const rows = [
        { label: t('essayIntro'), data: fb.intro, target: '20–30%' },
        { label: t('essayBody'), data: fb.body, target: '60–70%' },
        { label: t('essayConclusion'), data: fb.conclusion, target: '10–20%' }
      ];
      return `
        <div class="bg-creamSoft border border-rule rounded-xl p-5">
          <h4 class="font-editorial font-bold text-base text-ink mb-3">${t('essayFeedbackTitle')}</h4>
          <div class="grid grid-cols-2 gap-3 mb-4 text-xs">
            <div class="p-3 rounded-lg bg-cream border border-rule">
              <span class="text-inkSoft block">${t('wordCountLabel')}</span>
              <strong class="text-sm ${fb.wordRangeOk ? 'text-emerald-700' : 'text-amber-700'}">${fb.totalWords} / 300–400</strong>
            </div>
            <div class="p-3 rounded-lg bg-cream border border-rule">
              <span class="text-inkSoft block">${t('partsDetectedLabel')}</span>
              <strong class="text-sm ${fb.partsOk ? 'text-emerald-700' : 'text-amber-700'}">${fb.partsCount} / 3</strong>
            </div>
          </div>

          <div class="space-y-2 text-xs">
            ${rows.map(r => `
              <div class="flex items-center justify-between p-2.5 rounded-lg bg-cream border border-rule/70">
                <span class="font-semibold text-ink">${r.label} <span class="text-inkSoft font-normal">(${r.target})</span></span>
                <span class="font-semibold ${r.data.ok ? 'text-emerald-700' : 'text-amber-700'}">
                  ${r.data.pct}% (${r.data.words}) — ${r.data.ok ? t('essayStatusGood') : t('essayStatusWarn')}
                </span>
              </div>
            `).join('')}
          </div>
        </div>
      `;
    }

    /*************************************************************************
     * 12. MATURA SIMULATION + TOP-LEFT QUIZ NAVIGATION PANEL
     *************************************************************************/
    function isQuestionAnswered(qId, ans) {
      if (ans === undefined || ans === null) return false;
      if (Array.isArray(ans)) return ans.length > 0;
      return String(ans).trim().length > 0;
    }

    function renderQuizNavigationPanel(sim, isReview) {
      const gradedMap = {};
      if (isReview) {
        sim.questionIds.forEach(qId => {
          const q = QUESTIONS.find(item => item.id === qId);
          gradedMap[qId] = gradeQuestion(q, sim.answers[qId]);
        });
      }

      return `
        <aside class="lg:w-64 shrink-0">
          <div class="lg:sticky lg:top-20 bg-creamSoft border border-rule rounded-xl p-4 shadow-sm">
            <div class="flex items-center justify-between mb-3 pb-2 border-b border-rule/80">
              <h3 class="text-xs font-bold uppercase tracking-wider text-ink">${t('quizNavTitle')}</h3>
              <span class="text-[11px] font-semibold text-inkSoft">${sim.questionIds.length}</span>
            </div>

            <div class="grid grid-cols-5 gap-1.5">
              ${sim.questionIds.map((qId, idx) => {
                const isCurrent = !isReview && sim.currentQuestionIndex === idx;
                const answered = isQuestionAnswered(qId, sim.answers[qId]);

                let boxClasses = '';
                if (isReview) {
                  const status = gradedMap[qId].status;
                  if (status === 'correct') {
                    // Зелена боја: 100% точно
                    boxClasses = 'bg-emerald-600 text-white border-emerald-700 hover:bg-emerald-700';
                  } else if (status === 'partial') {
                    // Жолта боја: делумно точно
                    boxClasses = 'bg-amber-400 text-ink border-amber-500 hover:bg-amber-500';
                  } else {
                    // Црвена боја: грешно / неодговорено
                    boxClasses = 'bg-rose-600 text-white border-rose-700 hover:bg-rose-700';
                  }
                } else {
                  // За време на решавање (без откривање точно/грешно)
                  if (isCurrent) {
                    boxClasses = 'bg-sageDark text-cream border-sageDark ring-2 ring-sage/40';
                  } else if (answered) {
                    boxClasses = 'bg-sageMist text-ink border-sage/60 hover:border-sageDark';
                  } else {
                    boxClasses = 'bg-cream text-ink border-rule hover:border-sage';
                  }
                }

                return `
                  <button type="button"
                    onclick="jumpToSimQuestion(${idx})"
                    title="#${idx + 1}"
                    class="h-9 rounded-md border text-xs font-bold flex items-center justify-center transition-all ${boxClasses}">
                    ${idx + 1}
                  </button>
                `;
              }).join('')}
            </div>

            ${isReview ? `
              <div class="mt-3.5 pt-3 border-t border-rule/80 space-y-1.5 text-[11px] text-inkSoft">
                <div class="flex items-center gap-2">
                  <span class="w-3 h-3 rounded-sm bg-emerald-600 inline-block shrink-0"></span>
                  <span>${t('quizNavLegendCorrect')}</span>
                </div>
                <div class="flex items-center gap-2">
                  <span class="w-3 h-3 rounded-sm bg-amber-400 inline-block shrink-0"></span>
                  <span>${t('quizNavLegendPartial')}</span>
                </div>
                <div class="flex items-center gap-2">
                  <span class="w-3 h-3 rounded-sm bg-rose-600 inline-block shrink-0"></span>
                  <span>${t('quizNavLegendWrong')}</span>
                </div>
              </div>
            ` : `
              <p class="mt-3 pt-2.5 border-t border-rule/70 text-[11px] text-inkSoft">
                ${t('quizNavActiveHint')}
              </p>
            `}
          </div>
        </aside>
      `;
    }

    function renderSimulationTab(subj) {
      const sim = state.simSession;

      // Briefing
      if (!sim || sim.subjectId !== subj.id) {
        return `
          <div class="max-w-xl bg-creamSoft border border-rule rounded-xl p-6 sm:p-8">
            <h2 class="font-editorial font-bold text-xl text-ink mb-4">${t('simBriefingTitle')}</h2>
            <ul class="space-y-2.5 text-sm text-inkSoft mb-6 list-disc pl-5">
              <li>${t('simRuleTime')}</li>
              <li>${subj.isMath ? t('simRuleContentMath') : t('simRuleContentLang')}</li>
            </ul>

            <div class="flex flex-wrap items-center gap-3">
              <button onclick="startSimulation('${subj.id}')"
                class="px-5 py-2.5 rounded-lg bg-sage hover:bg-sageDark text-cream text-sm font-semibold transition-colors">
                ${t('startSimBtn')}
              </button>
              <button onclick="openPrintModal()"
                class="px-4 py-2.5 rounded-lg border border-rule bg-cream hover:border-sage text-sm font-semibold text-ink transition-colors">
                ${t('printTestBtn')}
              </button>
            </div>
          </div>
        `;
      }

      // Active Simulation Mode (with Top-Left Quiz Navigation Panel)
      if (sim.phase === 'active') {
        const mins = Math.floor(sim.remainingSeconds / 60);
        const secs = sim.remainingSeconds % 60;
        const timeStr = `${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`;
        const essayWords = countWords(sim.essayText || '');

        return `
          <div>
            <!-- Top Simulation Bar -->
            <div class="sticky top-14 z-20 bg-cream/95 backdrop-blur border-b border-rule py-3 mb-6 flex flex-wrap items-center justify-between gap-3">
              <div class="flex items-center gap-3">
                <button onclick="exitSimulation()" class="text-xs font-semibold text-inkSoft hover:text-ink">
                  ${t('exitFocusBtn')}
                </button>
                <span class="px-3 py-1 rounded-md bg-creamSoft border border-rule font-mono text-sm font-bold text-sageDark">
                  ⏱ ${timeStr}
                </span>
              </div>

              ${!subj.isMath ? `
                <div class="inline-flex bg-creamSoft border border-rule rounded-lg p-0.5 text-xs font-semibold">
                  <button onclick="setSimPart('test')"
                    class="px-3 py-1.5 rounded-md ${sim.activePart === 'test' ? 'bg-sage text-cream' : 'text-inkSoft'}">
                    ${t('part1Test')}
                  </button>
                  <button onclick="setSimPart('essay')"
                    class="px-3 py-1.5 rounded-md ${sim.activePart === 'essay' ? 'bg-sage text-cream' : 'text-inkSoft'}">
                    ${t('part2Essay')}
                  </button>
                </div>
              ` : ''}

              <div class="flex items-center gap-2">
                <button onclick="toggleSimOmr()"
                  class="px-3 py-1.5 rounded-lg border border-rule bg-creamSoft text-xs font-semibold text-ink hover:border-sage">
                  ${t('omrToggleBtn')}
                </button>
                <button onclick="finishSimulation()"
                  class="px-4 py-1.5 rounded-lg bg-sageDark hover:bg-ink text-cream text-xs font-semibold">
                  ${t('finishSimBtn')}
                </button>
              </div>
            </div>

            <!-- Main Layout: Top-Left Quiz Navigation + Content -->
            <div class="flex flex-col lg:flex-row items-start gap-6">
              ${renderQuizNavigationPanel(sim, false)}

              <div class="flex-1 w-full min-w-0 grid grid-cols-1 ${sim.showOmr ? 'xl:grid-cols-12' : ''} gap-6">
                <div class="${sim.showOmr ? 'xl:col-span-8' : ''}">
                  ${sim.activePart === 'essay' && !subj.isMath ? `
                    <div class="bg-creamSoft border border-rule rounded-xl p-5 sm:p-6">
                      <p class="text-xs font-bold uppercase tracking-wider text-sageDark mb-2">${t('part2Essay')}</p>
                      <p class="font-editorial font-semibold text-base text-ink mb-4">${escapeHtml(sim.essayPrompt)}</p>
                      <textarea onkeydown="handleEssayTabKey(event)"
                        oninput="updateSimEssay(this.value)"
                        rows="14"
                        placeholder="${t('essayPlaceholder')}"
                        class="w-full px-4 rounded-lg border border-rule focus:border-sage focus:outline-none text-sm text-ink lined-paper font-editorial">${escapeHtml(sim.essayText || '')}</textarea>
                      <div class="mt-2 text-xs font-semibold text-inkSoft">
                        ${t('wordCountLabel')}: ${essayWords} / 300–400
                      </div>
                    </div>
                  ` : `
                    <div class="space-y-5">
                      ${sim.questionIds.map((qId, idx) => {
                        const q = QUESTIONS.find(item => item.id === qId);
                        const isHighlighted = sim.currentQuestionIndex === idx;
                        return `
                          <div id="sim-q-${idx}"
                            onclick="setSimCurrentQuestion(${idx})"
                            class="bg-creamSoft border ${isHighlighted ? 'border-sage ring-1 ring-sage/30' : 'border-rule'} rounded-xl p-5 sm:p-6 scroll-mt-28 transition-all">
                            ${q.source ? `<div class="text-[11px] font-semibold uppercase tracking-wider text-sageMuted mb-1.5">${escapeHtml(q.source)}</div>` : ''}
                            <p class="font-editorial font-semibold text-base text-ink mb-4">
                              <span class="text-sageDark mr-1.5">${idx + 1}.</span>
                              ${escapeHtml(getLocalizedText(q.text, subj.id))}
                            </p>
                            ${renderQuestionInput(q, subj, sim.answers[qId], 'sim', idx)}
                          </div>
                        `;
                      }).join('')}
                    </div>
                  `}
                </div>

                ${sim.showOmr ? `
                  <div class="xl:col-span-4">
                    ${renderOmrSidebar(sim, subj)}
                  </div>
                ` : ''}
              </div>
            </div>
          </div>
        `;
      }

      // Simulation Review Mode (with Color-Coded Quiz Navigation Panel: Green / Yellow / Red)
      const graded = gradeSession(sim.questionIds, sim.answers);
      const pct = graded.maxScore > 0 ? Math.round((graded.score / graded.maxScore) * 100) : 0;
      const dic = calculateDicGrade(pct);
      const essayFb = !subj.isMath ? analyzeEssay(sim.essayText || '') : null;

      return `
        <div class="flex flex-col lg:flex-row items-start gap-6">
          ${renderQuizNavigationPanel(sim, true)}

          <div class="flex-1 w-full min-w-0 space-y-6">
            <div class="bg-creamSoft border border-rule rounded-xl p-6">
              <div class="flex flex-wrap items-center justify-between gap-4 mb-5">
                <h2 class="font-editorial font-bold text-xl text-ink">${t('simResultsTitle')}</h2>
                <div class="flex items-center gap-2">
                  ${!isGuest() && !sim.saved ? `
                    <button onclick="saveCurrentSimulation()"
                      class="px-4 py-2 rounded-lg bg-sage hover:bg-sageDark text-cream text-xs font-semibold">
                      ${t('saveSimBtn')}
                    </button>
                  ` : ''}
                  <button onclick="resetSimulation()"
                    class="px-4 py-2 rounded-lg border border-rule bg-cream text-xs font-semibold text-ink hover:border-sage">
                    ${t('newTestBtn')}
                  </button>
                </div>
              </div>

              <div class="grid grid-cols-3 gap-3 text-center">
                <div class="p-3.5 rounded-lg bg-cream border border-rule">
                  <span class="text-xs text-inkSoft block mb-1">${t('scoreLabel')}</span>
                  <strong class="text-lg font-bold text-ink">${graded.score} / ${graded.maxScore} (${pct}%)</strong>
                </div>
                <div class="p-3.5 rounded-lg bg-cream border border-rule">
                  <span class="text-xs text-inkSoft block mb-1">${t('dicGradeLabel')}</span>
                  <strong class="text-lg font-bold text-sageDark">${dic.grade}</strong>
                </div>
                <div class="p-3.5 rounded-lg bg-cream border border-rule">
                  <span class="text-xs text-inkSoft block mb-1">${t('dicPercentileLabel')}</span>
                  <strong class="text-lg font-bold text-ink">${t('percentileSuffix', { p: dic.percentile })}</strong>
                </div>
              </div>
            </div>

            ${essayFb ? `
              <div>
                <h3 class="text-xs font-bold uppercase tracking-wider text-inkSoft mb-2">${t('submittedEssayLabel')}</h3>
                ${renderEssayFeedbackCard(essayFb)}
              </div>
            ` : ''}

            <div class="space-y-4">
              ${graded.details.map((item, i) => renderReviewQuestionCard(item, i, subj, `sim-review-q-${i}`)).join('')}
            </div>
          </div>
        </div>
      `;
    }

    function renderOmrSidebar(sim, subj) {
      const letters = subj.bubbleLetters;
      return `
        <div class="sticky top-28 bg-creamSoft border border-rule rounded-xl p-4">
          <div class="flex items-center justify-between mb-3 pb-2 border-b border-rule">
            <h3 class="text-xs font-bold uppercase tracking-wider text-ink">${t('omrSheetTitle')}</h3>
            <button onclick="openOmrGuideModal()" class="text-xs font-semibold text-sageDark hover:underline">
              ${t('omrGuideBtn')}
            </button>
          </div>

          <div class="space-y-2 max-h-[60vh] overflow-y-auto pr-1">
            ${sim.questionIds.map((qId, idx) => {
              const q = QUESTIONS.find(item => item.id === qId);
              const ans = sim.answers[qId];
              return `
                <div onclick="jumpToSimQuestion(${idx})" class="cursor-pointer flex items-center justify-between py-1 px-2 rounded bg-cream border border-rule/60 text-xs hover:border-sage">
                  <span class="font-bold text-inkSoft w-6">${idx + 1}.</span>
                  ${q.type === 'fill' ? `
                    <span class="text-[11px] font-medium text-sageDark truncate max-w-[140px]">
                      ${ans ? escapeHtml(ans) : `[ ${t('omrOpenBoxLabel')} ]`}
                    </span>
                  ` : `
                    <div class="flex items-center gap-1.5">
                      ${letters.map((ltr, optIdx) => {
                        const filled = q.type === 'single'
                          ? Number(ans) === optIdx && ans !== undefined && ans !== ''
                          : Array.isArray(ans) && ans.map(Number).includes(optIdx);
                        return `
                          <span class="w-5 h-5 rounded-full border flex items-center justify-center text-[10px] font-bold ${
                            filled ? 'bg-ink text-cream border-ink' : 'border-inkSoft text-inkSoft'
                          }">${ltr}</span>
                        `;
                      }).join('')}
                    </div>
                  `}
                </div>
              `;
            }).join('')}
          </div>
        </div>
      `;
    }

    /*************************************************************************
     * 13. TAB 5: MY SAVED
     *************************************************************************/
    function renderSavedTab(subj) {
      if (isGuest()) return renderGuestGate();

      const subTabs = subj.isMath
        ? [
            { id: 'tests', label: t('savedTestsTab') },
            { id: 'sims', label: t('savedSimTab') }
          ]
        : [
            { id: 'tests', label: t('savedTestsTab') },
            { id: 'essays', label: t('savedEssaysTab') },
            { id: 'sims', label: t('savedSimTab') }
          ];

      if (subj.isMath && state.savedSubTab === 'essays') state.savedSubTab = 'tests';

      const tests = (state.account.savedTests || []).filter(x => x.subjectId === subj.id);
      const essays = (state.account.savedEssays || []).filter(x => x.subjectId === subj.id);
      const sims = (state.account.savedSimulations || []).filter(x => x.subjectId === subj.id);

      return `
        <div class="max-w-3xl">
          <div class="flex gap-2 mb-6">
            ${subTabs.map(st => `
              <button onclick="setSavedSubTab('${st.id}')"
                class="px-3.5 py-1.5 rounded-lg text-xs font-bold border transition-colors ${
                  state.savedSubTab === st.id
                    ? 'bg-sage text-cream border-sage'
                    : 'bg-creamSoft text-inkSoft border-rule hover:text-ink'
                }">
                ${st.label}
              </button>
            `).join('')}
          </div>

          ${state.savedSubTab === 'tests' ? (
            tests.length === 0 ? `<p class="text-sm text-inkSoft">${t('noSavedTests')}</p>` : `
              <div class="space-y-3">
                ${tests.map(item => `
                  <div class="bg-creamSoft border border-rule rounded-xl p-4 flex flex-wrap items-center justify-between gap-3">
                    <div>
                      <h4 class="font-editorial font-bold text-base text-ink">${escapeHtml(item.title)}</h4>
                      <p class="text-xs text-inkSoft mt-0.5">${item.date} · ${t('scoreLabel')}: ${item.score}/${item.maxScore}</p>
                    </div>
                    <div class="flex items-center gap-2">
                      <button onclick="reviewSavedTest('${item.id}')" class="px-3 py-1.5 rounded-md bg-sage text-cream text-xs font-semibold">${t('reviewBtn')}</button>
                      <button onclick="retakeSavedTest('${item.id}')" class="px-3 py-1.5 rounded-md border border-rule bg-cream text-xs font-semibold text-ink">${t('retakeBtn')}</button>
                      <button onclick="deleteSavedItem('savedTests', '${item.id}')" class="px-2.5 py-1.5 rounded-md text-xs text-rose-700 hover:bg-rose-50">${t('deleteBtn')}</button>
                    </div>
                  </div>
                `).join('')}
              </div>
            `
          ) : ''}

          ${state.savedSubTab === 'essays' ? (
            essays.length === 0 ? `<p class="text-sm text-inkSoft">${t('noSavedEssays')}</p>` : `
              <div class="space-y-3">
                ${essays.map(item => `
                  <div class="bg-creamSoft border border-rule rounded-xl p-4 flex flex-wrap items-center justify-between gap-3">
                    <div>
                      <h4 class="font-editorial font-bold text-base text-ink">${escapeHtml(item.title)}</h4>
                      <p class="text-xs text-inkSoft mt-0.5">${item.date} · ${countWords(item.text)} ${t('wordCountLabel').toLowerCase()}</p>
                    </div>
                    <div class="flex items-center gap-2">
                      <button onclick="openSavedEssay('${item.id}')" class="px-3 py-1.5 rounded-md bg-sage text-cream text-xs font-semibold">${t('openInEditorBtn')}</button>
                      <button onclick="deleteSavedItem('savedEssays', '${item.id}')" class="px-2.5 py-1.5 rounded-md text-xs text-rose-700 hover:bg-rose-50">${t('deleteBtn')}</button>
                    </div>
                  </div>
                `).join('')}
              </div>
            `
          ) : ''}

          ${state.savedSubTab === 'sims' ? (
            sims.length === 0 ? `<p class="text-sm text-inkSoft">${t('noSavedSims')}</p>` : `
              <div class="space-y-3">
                ${sims.map(item => `
                  <div class="bg-creamSoft border border-rule rounded-xl p-4 flex flex-wrap items-center justify-between gap-3">
                    <div>
                      <h4 class="font-editorial font-bold text-base text-ink">${escapeHtml(item.title)}</h4>
                      <p class="text-xs text-inkSoft mt-0.5">${item.date} · ${t('dicGradeLabel')}: ${item.grade} (${item.score}/${item.maxScore})</p>
                    </div>
                    <div class="flex items-center gap-2">
                      <button onclick="reviewSavedSim('${item.id}')" class="px-3 py-1.5 rounded-md bg-sage text-cream text-xs font-semibold">${t('reviewBtn')}</button>
                      <button onclick="deleteSavedItem('savedSimulations', '${item.id}')" class="px-2.5 py-1.5 rounded-md text-xs text-rose-700 hover:bg-rose-50">${t('deleteBtn')}</button>
                    </div>
                  </div>
                `).join('')}
              </div>
            `
          ) : ''}
        </div>
      `;
    }

    /*************************************************************************
     * 14. MODALS & PRINT TEMPLATE
     *************************************************************************/
    function renderModal() {
      const root = document.getElementById('modal-root');
      if (!state.modal) {
        root.innerHTML = '';
        return;
      }

      if (state.modal === 'account') {
        root.innerHTML = `
          <div class="fixed inset-0 z-50 bg-ink/45 flex items-center justify-center p-4">
            <div class="bg-creamSoft border border-rule rounded-xl max-w-md w-full p-6 space-y-5 shadow-xl">
              <div class="flex items-center justify-between pb-3 border-b border-rule">
                <h3 class="font-editorial font-bold text-lg text-ink">${t('accountModalTitle')}</h3>
                <button onclick="closeModal()" class="text-sm text-inkSoft hover:text-ink">✕</button>
              </div>

              <div class="p-4 rounded-lg bg-cream border border-rule space-y-2">
                <h4 class="font-bold text-sm text-ink">${t('accountDemoTitle')}</h4>
                <p class="text-xs text-inkSoft">${t('accountDemoDesc')}</p>
                <div class="flex gap-2 pt-1">
                  <button onclick="useDemoProfile()" class="px-3 py-1.5 rounded-md bg-sage text-cream text-xs font-semibold">${t('switchToDemoBtn')}</button>
                  <button onclick="resetDemoProfile()" class="px-3 py-1.5 rounded-md border border-rule bg-creamSoft text-xs font-semibold text-ink">${t('resetDemoBtn')}</button>
                </div>
              </div>

              <div class="p-4 rounded-lg bg-cream border border-rule space-y-2.5">
                <h4 class="font-bold text-sm text-ink">${t('accountPersonalTitle')}</h4>
                <input id="prof-name" type="text" placeholder="${t('namePlaceholder')}" class="w-full px-3 py-2 rounded-md bg-creamSoft border border-rule text-xs" />
                <input id="prof-email" type="email" placeholder="${t('emailPlaceholder')}" class="w-full px-3 py-2 rounded-md bg-creamSoft border border-rule text-xs" />
                <button onclick="savePersonalProfile()" class="px-3 py-1.5 rounded-md bg-sageDark text-cream text-xs font-semibold">${t('saveProfileBtn')}</button>
              </div>

              <div class="p-4 rounded-lg bg-cream border border-rule space-y-2">
                <h4 class="font-bold text-sm text-ink">${t('accountGuestTitle')}</h4>
                <p class="text-xs text-inkSoft">${t('accountGuestDesc')}</p>
                <button onclick="switchToGuest()" class="px-3 py-1.5 rounded-md border border-rule bg-creamSoft text-xs font-semibold text-ink">${t('switchToGuestBtn')}</button>
              </div>
            </div>
          </div>
        `;
      } else if (state.modal === 'omrGuide') {
        root.innerHTML = `
          <div class="fixed inset-0 z-50 bg-ink/45 flex items-center justify-center p-4">
            <div class="bg-creamSoft border border-rule rounded-xl max-w-md w-full p-6 space-y-4 shadow-xl">
              <div class="flex items-center justify-between pb-3 border-b border-rule">
                <h3 class="font-editorial font-bold text-lg text-ink">${t('omrGuideTitle')}</h3>
                <button onclick="closeModal()" class="text-sm text-inkSoft hover:text-ink">✕</button>
              </div>
              <ul class="space-y-2 text-xs text-ink leading-relaxed list-disc pl-4">
                <li>${t('omrGuideStep1')}</li>
                <li>${t('omrGuideStep2')}</li>
                <li>${t('omrGuideStep3')}</li>
                <li>${t('omrGuideStep4')}</li>
              </ul>
              <div class="grid grid-cols-2 gap-3 pt-2 text-center text-xs">
                <div class="p-3 rounded-lg bg-cream border border-emerald-600/50">
                  <div class="w-6 h-6 rounded-full bg-ink mx-auto mb-1.5"></div>
                  <strong class="text-emerald-800">${t('omrCorrectLabel')}</strong>
                </div>
                <div class="p-3 rounded-lg bg-cream border border-rose-600/50">
                  <div class="w-6 h-6 rounded-full border-2 border-ink flex items-center justify-center mx-auto mb-1.5 font-bold">✓</div>
                  <strong class="text-rose-800">${t('omrIncorrectLabel')}</strong>
                </div>
              </div>
              <button onclick="closeModal()" class="w-full py-2 rounded-lg bg-sage text-cream text-xs font-semibold">${t('closeBtn')}</button>
            </div>
          </div>
        `;
      } else if (state.modal === 'print') {
        const subj = getSubject(state.selectedSubjectId);
        root.innerHTML = `
          <div class="fixed inset-0 z-50 bg-ink/45 flex items-center justify-center p-4">
            <div class="bg-creamSoft border border-rule rounded-xl max-w-md w-full p-6 space-y-4 shadow-xl">
              <div class="flex items-center justify-between pb-3 border-b border-rule">
                <h3 class="font-editorial font-bold text-lg text-ink">${t('printModalTitle')}</h3>
                <button onclick="closeModal()" class="text-sm text-inkSoft hover:text-ink">✕</button>
              </div>

              <div class="space-y-3 text-sm text-ink">
                <label class="flex items-center gap-2.5 cursor-pointer">
                  <input type="checkbox" ${state.printConfig.includeOmr ? 'checked' : ''}
                    onchange="state.printConfig.includeOmr = this.checked" class="accent-sage w-4 h-4">
                  <span>${t('printIncludeOmr')}</span>
                </label>

                ${!subj.isMath ? `
                  <label class="flex items-center gap-2.5 cursor-pointer">
                    <input type="checkbox" ${state.printConfig.includeEssay ? 'checked' : ''}
                      onchange="state.printConfig.includeEssay = this.checked" class="accent-sage w-4 h-4">
                    <span>${t('printIncludeEssay')}</span>
                  </label>
                ` : ''}
              </div>

              <div class="flex justify-end gap-2 pt-3">
                <button onclick="closeModal()" class="px-4 py-2 rounded-lg border border-rule bg-cream text-xs font-semibold">${t('cancelBtn')}</button>
                <button onclick="executePrint()" class="px-4 py-2 rounded-lg bg-sage text-cream text-xs font-semibold">${t('printNowBtn')}</button>
              </div>
            </div>
          </div>
        `;
      }
    }

    function executePrint() {
      const subj = getSubject(state.selectedSubjectId);
      const qIds = buildQuestionSet(subj.id, 12);
      const letters = subj.bubbleLetters;
      const outlines = ESSAY_OUTLINES[subj.id] || ESSAY_OUTLINES.mk;

      let html = `
        <div>
          <h1 style="font-size:16pt;font-weight:700;margin-bottom:4px;">ДРЖАВНА МАТУРА — ${escapeHtml(subj.names[state.uiLang] || subj.names.mk)}</h1>
          <p style="font-size:10pt;margin-bottom:16px;border-bottom:1px solid #000;padding-bottom:8px;">Име и презиме: ____________________________________ &nbsp;&nbsp; Датум: ______________</p>
          ${qIds.map((id, idx) => {
            const q = QUESTIONS.find(item => item.id === id);
            return `
              <div class="print-avoid-break" style="margin-bottom:14px;">
                <p style="font-weight:600;margin-bottom:6px;">${idx + 1}. ${escapeHtml(getLocalizedText(q.text, subj.id))}</p>
                ${q.type === 'fill'
                  ? `<p style="margin-left:16px;">Одговор: _________________________________________</p>`
                  : `<div style="margin-left:16px;">
                      ${q.options.map((opt, oi) => `<div style="margin-bottom:3px;"><strong>${letters[oi]})</strong> ${escapeHtml(getLocalizedText(opt, subj.id))}</div>`).join('')}
                    </div>`
                }
              </div>
            `;
          }).join('')}
        </div>
      `;

      if (state.printConfig.includeOmr) {
        html += `
          <div class="print-page-break">
            <h2 style="font-size:14pt;font-weight:700;margin-bottom:12px;">OMR ЛИСТ ЗА ОДГОВОРИ — ${escapeHtml(subj.names[state.uiLang] || subj.names.mk)}</h2>
            ${qIds.map((id, idx) => {
              const q = QUESTIONS.find(item => item.id === id);
              return `
                <div style="display:flex;align-items:center;margin-bottom:8px;">
                  <span style="width:32px;font-weight:700;">${idx + 1}.</span>
                  ${q.type === 'fill'
                    ? `<span style="border:1px solid #000;padding:2px 14px;font-size:9pt;">[ Дополнување ]</span>`
                    : letters.map(l => `<span class="omr-print-bubble">${l}</span>`).join('')
                  }
                </div>
              `;
            }).join('')}
          </div>
        `;
      }

      if (!subj.isMath && state.printConfig.includeEssay) {
        html += `
          <div class="print-page-break">
            <h2 style="font-size:14pt;font-weight:700;margin-bottom:6px;">ДЕЛ ЗА ЕСЕЈ (300 – 400 зборови)</h2>
            <p style="font-size:10pt;margin-bottom:14px;"><strong>Тема:</strong> ${escapeHtml(outlines[0].prompt)}</p>
            ${Array.from({ length: 28 }).map(() => `<div class="essay-print-line"></div>`).join('')}
          </div>
        `;
      }

      document.getElementById('print-area').innerHTML = html;
      closeModal();
      setTimeout(() => window.print(), 100);
    }

    /*************************************************************************
     * 15. EVENT HANDLERS & NAVIGATION
     *************************************************************************/
    function render() {
      const shell = document.getElementById('app-shell');
      shell.innerHTML = renderHeader() + (state.view === 'landing' ? renderLanding() : renderSubjectWorkspace());
      renderModal();
    }

    function setUiLang(lang) {
      state.uiLang = lang;
      persistState();
      render();
    }

    function navigateLanding() {
      stopSimTimer();
      state.view = 'landing';
      state.activeTopicId = null;
      render();
    }

    function openSubject(id) {
      stopSimTimer();
      state.selectedSubjectId = id;
      state.view = 'subject';
      state.activeTab = 'theory';
      state.activeTopicId = null;
      const maxAvailable = QUESTIONS.filter(q => q.subjectId === id).length;
      state.testConfig = { count: Math.min(8, maxAvailable), topicMode: 'all', selectedTopics: [] };
      render();
    }

    function switchTab(tabId) {
      stopSimTimer();
      state.activeTab = tabId;
      state.activeTopicId = null;
      render();
    }

    // Theory
    function setTheoryFilter(f) { state.theoryFilter = f; render(); }
    function openTopic(id) { state.activeTopicId = id; render(); }
    function closeTopic() { state.activeTopicId = null; render(); }
    function toggleTopicComplete(id) {
      if (isGuest()) return;
      const list = state.account.completedTopics || [];
      const idx = list.indexOf(id);
      if (idx >= 0) list.splice(idx, 1);
      else list.push(id);
      state.account.completedTopics = list;
      persistState();
      render();
    }

    // Practice Test
    function setTestCount(c) { state.testConfig.count = c; render(); }
    function setTestTopicMode(m) { state.testConfig.topicMode = m; render(); }
    function toggleTestTopic(id) {
      const arr = state.testConfig.selectedTopics;
      const idx = arr.indexOf(id);
      if (idx >= 0) arr.splice(idx, 1);
      else arr.push(id);
      render();
    }
    function startPracticeTest(subjectId) {
      const topicIds = state.testConfig.topicMode === 'custom' ? state.testConfig.selectedTopics : null;
      if (state.testConfig.topicMode === 'custom' && (!topicIds || topicIds.length === 0)) {
        showToast(t('selectAtLeastOneTopic'));
        return;
      }
      const qIds = buildQuestionSet(subjectId, state.testConfig.count, topicIds);
      state.testSession = {
        subjectId,
        phase: 'active',
        questionIds: qIds,
        currentIndex: 0,
        answers: {},
        onlyIncorrect: false,
        saved: false
      };
      render();
    }
    function exitPracticeTest() { state.testSession = null; render(); }
    function resetPracticeTest() { state.testSession = null; render(); }
    function moveTestQuestion(delta) {
      if (!state.testSession) return;
      const next = state.testSession.currentIndex + delta;
      if (next >= 0 && next < state.testSession.questionIds.length) {
        state.testSession.currentIndex = next;
        render();
      }
    }
    function answerTestSingle(qId, idx) {
      state.testSession.answers[qId] = idx;
      render();
    }
    function answerTestMulti(qId, idx) {
      const cur = Array.isArray(state.testSession.answers[qId]) ? [...state.testSession.answers[qId]] : [];
      const pos = cur.indexOf(idx);
      if (pos >= 0) cur.splice(pos, 1);
      else if (cur.length < 2) cur.push(idx);
      else { cur.shift(); cur.push(idx); }
      state.testSession.answers[qId] = cur;
      render();
    }
    function answerTestFill(qId, val) {
      state.testSession.answers[qId] = val;
    }
    function finishPracticeTest() {
      state.testSession.phase = 'review';
      render();
    }
    function toggleTestOnlyIncorrect() {
      state.testSession.onlyIncorrect = !state.testSession.onlyIncorrect;
      render();
    }
    function saveCurrentTest() {
      if (isGuest() || !state.testSession) return;
      const sess = state.testSession;
      const graded = gradeSession(sess.questionIds, sess.answers);
      const subj = getSubject(sess.subjectId);
      state.account.savedTests.unshift({
        id: 'test_' + Date.now(),
        subjectId: sess.subjectId,
        title: `${subj.names[state.uiLang] || subj.names.mk} — Тест (${sess.questionIds.length})`,
        date: new Date().toISOString().slice(0, 10),
        score: graded.score,
        maxScore: graded.maxScore,
        questionIds: sess.questionIds,
        answers: { ...sess.answers }
      });
      sess.saved = true;
      persistState();
      showToast(t('savedSuccess'));
      render();
    }

    // Essay
    function setEssayPromptIdx(val) { state.essayDraft.promptIdx = Number(val); render(); }
    function setEssayTitle(val) { state.essayDraft.title = val; }
    function updateEssayText(val) {
      state.essayDraft.text = val;
      const words = countWords(val);
      const parts = analyzeEssay(val).partsCount;
      const counters = document.querySelectorAll('#essay-editor-textarea + div span');
      if (counters[0]) counters[0].textContent = `${t('wordCountLabel')}: ${words} / 300–400`;
      if (counters[1]) counters[1].textContent = `${t('partsDetectedLabel')}: ${parts} / 3`;
    }
    function handleEssayTabKey(e) {
      if (e.key === 'Tab') {
        e.preventDefault();
        const ta = e.target;
        const start = ta.selectionStart;
        const end = ta.selectionEnd;
        ta.value = ta.value.substring(0, start) + '    ' + ta.value.substring(end);
        ta.selectionStart = ta.selectionEnd = start + 4;
        if (state.activeTab === 'essay') updateEssayText(ta.value);
        else if (state.simSession) state.simSession.essayText = ta.value;
      }
    }
    function runEssayCheck() {
      state.essayDraft.feedback = analyzeEssay(state.essayDraft.text);
      render();
    }
    function saveCurrentEssay() {
      if (isGuest()) return;
      const subj = getSubject(state.selectedSubjectId);
      const outlines = ESSAY_OUTLINES[subj.id] || ESSAY_OUTLINES.mk;
      const prompt = outlines[state.essayDraft.promptIdx]?.prompt || outlines[0].prompt;
      const title = state.essayDraft.title.trim() || prompt.slice(0, 48) + '...';
      state.account.savedEssays.unshift({
        id: 'essay_' + Date.now(),
        subjectId: subj.id,
        title,
        prompt,
        date: new Date().toISOString().slice(0, 10),
        text: state.essayDraft.text
      });
      persistState();
      showToast(t('savedSuccess'));
      render();
    }

    // Simulation + Quiz Navigation Actions
    function stopSimTimer() {
      if (simTimerInterval) {
        clearInterval(simTimerInterval);
        simTimerInterval = null;
      }
    }
    function startSimulation(subjectId) {
      stopSimTimer();
      const subj = getSubject(subjectId);
      const maxPool = QUESTIONS.filter(q => q.subjectId === subjectId).length;
      const qIds = buildQuestionSet(subjectId, maxPool);
      const outlines = ESSAY_OUTLINES[subjectId] || ESSAY_OUTLINES.mk;

      state.simSession = {
        subjectId,
        phase: 'active',
        activePart: 'test',
        currentQuestionIndex: 0,
        remainingSeconds: 240 * 60,
        questionIds: qIds,
        answers: {},
        essayPrompt: outlines[0].prompt,
        essayText: '',
        showOmr: false,
        saved: false
      };

      simTimerInterval = setInterval(() => {
        if (!state.simSession || state.simSession.phase !== 'active') {
          stopSimTimer();
          return;
        }
        state.simSession.remainingSeconds--;
        if (state.simSession.remainingSeconds <= 0) {
          finishSimulation();
        } else {
          render();
        }
      }, 1000);

      render();
    }
    function exitSimulation() {
      stopSimTimer();
      state.simSession = null;
      render();
    }
    function resetSimulation() {
      stopSimTimer();
      state.simSession = null;
      render();
    }
    function setSimPart(part) {
      state.simSession.activePart = part;
      render();
    }
    function toggleSimOmr() {
      state.simSession.showOmr = !state.simSession.showOmr;
      render();
    }
    function setSimCurrentQuestion(idx) {
      if (!state.simSession || state.simSession.currentQuestionIndex === idx) return;
      state.simSession.currentQuestionIndex = idx;
      render();
    }
    function jumpToSimQuestion(idx) {
      if (!state.simSession) return;
      const isReview = state.simSession.phase === 'review';
      if (!isReview) {
        state.simSession.activePart = 'test';
        state.simSession.currentQuestionIndex = idx;
        render();
        setTimeout(() => {
          const el = document.getElementById(`sim-q-${idx}`);
          if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }, 30);
      } else {
        const el = document.getElementById(`sim-review-q-${idx}`);
        if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }
    }
    function answerSimSingle(qId, idx, simIdx) {
      state.simSession.answers[qId] = idx;
      if (typeof simIdx === 'number') state.simSession.currentQuestionIndex = simIdx;
      render();
    }
    function answerSimMulti(qId, idx, simIdx) {
      const cur = Array.isArray(state.simSession.answers[qId]) ? [...state.simSession.answers[qId]] : [];
      const pos = cur.indexOf(idx);
      if (pos >= 0) cur.splice(pos, 1);
      else if (cur.length < 2) cur.push(idx);
      else { cur.shift(); cur.push(idx); }
      state.simSession.answers[qId] = cur;
      if (typeof simIdx === 'number') state.simSession.currentQuestionIndex = simIdx;
      render();
    }
    function answerSimFill(qId, val, simIdx) {
      state.simSession.answers[qId] = val;
      if (typeof simIdx === 'number') state.simSession.currentQuestionIndex = simIdx;
    }
    function updateSimEssay(val) {
      state.simSession.essayText = val;
    }
    function finishSimulation() {
      stopSimTimer();
      state.simSession.phase = 'review';
      render();
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }
    function saveCurrentSimulation() {
      if (isGuest() || !state.simSession) return;
      const sim = state.simSession;
      const subj = getSubject(sim.subjectId);
      const graded = gradeSession(sim.questionIds, sim.answers);
      const pct = graded.maxScore > 0 ? Math.round((graded.score / graded.maxScore) * 100) : 0;
      const dic = calculateDicGrade(pct);
      state.account.savedSimulations.unshift({
        id: 'sim_' + Date.now(),
        subjectId: sim.subjectId,
        title: `${subj.names[state.uiLang] || subj.names.mk} — Симулација`,
        date: new Date().toISOString().slice(0, 10),
        score: graded.score,
        maxScore: graded.maxScore,
        grade: dic.grade,
        questionIds: sim.questionIds,
        answers: { ...sim.answers },
        essayText: sim.essayText || ''
      });
      sim.saved = true;
      persistState();
      showToast(t('savedSuccess'));
      render();
    }

    // Saved Items Actions
    function setSavedSubTab(st) { state.savedSubTab = st; render(); }
    function reviewSavedTest(id) {
      const item = state.account.savedTests.find(x => x.id === id);
      if (!item) return;
      state.activeTab = 'test';
      state.testSession = {
        subjectId: item.subjectId,
        phase: 'review',
        questionIds: item.questionIds,
        currentIndex: 0,
        answers: { ...item.answers },
        onlyIncorrect: false,
        saved: true
      };
      render();
    }
    function retakeSavedTest(id) {
      const item = state.account.savedTests.find(x => x.id === id);
      if (!item) return;
      state.activeTab = 'test';
      state.testSession = {
        subjectId: item.subjectId,
        phase: 'active',
        questionIds: item.questionIds,
        currentIndex: 0,
        answers: {},
        onlyIncorrect: false,
        saved: false
      };
      render();
    }
    function openSavedEssay(id) {
      const item = state.account.savedEssays.find(x => x.id === id);
      if (!item) return;
      state.activeTab = 'essay';
      state.essayDraft = {
        subjectId: item.subjectId,
        promptIdx: 0,
        title: item.title,
        text: item.text,
        feedback: analyzeEssay(item.text)
      };
      render();
    }
    function reviewSavedSim(id) {
      const item = state.account.savedSimulations.find(x => x.id === id);
      if (!item) return;
      state.activeTab = 'simulation';
      state.simSession = {
        subjectId: item.subjectId,
        phase: 'review',
        activePart: 'test',
        currentQuestionIndex: 0,
        remainingSeconds: 0,
        questionIds: item.questionIds,
        answers: { ...item.answers },
        essayPrompt: '',
        essayText: item.essayText || '',
        showOmr: false,
        saved: true
      };
      render();
    }
    function deleteSavedItem(collection, id) {
      state.account[collection] = (state.account[collection] || []).filter(x => x.id !== id);
      persistState();
      render();
    }

    // Account Modals
    function openAccountModal() { state.modal = 'account'; renderModal(); }
    function openOmrGuideModal() { state.modal = 'omrGuide'; renderModal(); }
    function openPrintModal() { state.modal = 'print'; renderModal(); }
    function closeModal() { state.modal = null; renderModal(); }
    function useDemoProfile() {
      state.account = createDemoProfile();
      persistState();
      closeModal();
      render();
    }
    function resetDemoProfile() {
      state.account = createDemoProfile();
      persistState();
      closeModal();
      render();
    }
    function savePersonalProfile() {
      const name = document.getElementById('prof-name').value.trim();
      const email = document.getElementById('prof-email').value.trim();
      if (!name) return;
      state.account = {
        type: 'personal',
        name,
        email,
        completedTopics: [],
        savedTests: [],
        savedEssays: [],
        savedSimulations: []
      };
      persistState();
      closeModal();
      render();
    }
    function switchToGuest() {
      state.account = { type: 'guest' };
      persistState();
      closeModal();
      render();
    }

    // Initial Boot
    render();
  </script>
</body>
</html>




