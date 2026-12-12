/* Матурко: landing + регистрација / најава / демо.
   Вклучи го ПОСЛЕ главниот <script>: <script src="landing.js"></script> */
(() => {
    const TXT = {
        mk: { h: 'Матурата, без паника.', sub: 'Теорија, тестови, есеј и целосна симулација на едно мирно место.', login: 'Најави се', signup: 'Регистрирај се', demo: 'Пробај го демото', guest: 'Разгледај како гостин', try: 'Пробај едно прашање', ok: 'Точно! 4! = 24.', no: 'Не е тоа. Пробај повторно.', what: 'Што ќе најдеш внатре', f: [['Теорија', 'Кратки лекции со решени примери.'], ['Тестови', '15, 30 или 45 прашања, без временски притисок.'], ['Есеј', 'Проверка на должина и структура.'], ['Симулација', '240 минути, OMR лист и печатење.']], subj: 'Предмети', end: 'Седни, земи кафе и започни.', name: 'Име и презиме', mail: 'Е-пошта', pass: 'Лозинка (најмалку 6 знаци)', local: 'Профилот се чува само на овој уред.', exists: 'Веќе постои профил со оваа е-пошта. Најави се.', bad: 'Погрешна е-пошта или лозинка.', err: 'Прелистувачот не дозволи зачувување. Отвори ја страната преку https.', out: 'Одјави се', reset: 'Ресетирај демо', close: 'Затвори' },
        sq: { h: 'Matura, pa panik.', sub: 'Teori, teste, ese dhe simulim i plotë në një vend të qetë.', login: 'Kyçu', signup: 'Regjistrohu', demo: 'Provo demon', guest: 'Shiko si mysafir', try: 'Provo një pyetje', ok: 'Saktë! 4! = 24.', no: 'Jo. Provo përsëri.', what: 'Çfarë gjen brenda', f: [['Teoria', 'Mësime të shkurtra me shembuj.'], ['Teste', '15, 30 ose 45 pyetje, pa presion kohor.'], ['Ese', 'Kontroll i gjatësisë dhe strukturës.'], ['Simulim', '240 minuta, fletë OMR dhe printim.']], subj: 'Lëndët', end: 'Ulu, merr një kafe dhe fillo.', name: 'Emri dhe mbiemri', mail: 'Email', pass: 'Fjalëkalimi (të paktën 6 shenja)', local: 'Profili ruhet vetëm në këtë pajisje.', exists: 'Ky email ka profil. Kyçu.', bad: 'Email ose fjalëkalim i gabuar.', err: 'Shfletuesi nuk lejoi ruajtjen. Hape faqen me https.', out: 'Dil', reset: 'Rivendos demon', close: 'Mbyll' },
        tr: { h: 'Panik yapmadan sınava.', sub: 'Konu anlatımı, testler, kompozisyon ve tam simülasyon tek bir sakin yerde.', login: 'Giriş yap', signup: 'Kayıt ol', demo: 'Demoyu dene', guest: 'Misafir olarak gez', try: 'Bir soru dene', ok: 'Doğru! 4! = 24.', no: 'Olmadı. Tekrar dene.', what: 'İçeride neler var', f: [['Teori', 'Çözümlü örneklerle kısa dersler.'], ['Testler', '15, 30 veya 45 soru, süre baskısı yok.'], ['Kompozisyon', 'Uzunluk ve yapı kontrolü.'], ['Simülasyon', '240 dakika, OMR formu ve yazdırma.']], subj: 'Dersler', end: 'Otur, kahveni al ve başla.', name: 'Ad ve soyad', mail: 'E-posta', pass: 'Şifre (en az 6 karakter)', local: 'Profil yalnızca bu cihazda saklanır.', exists: 'Bu e-posta kayıtlı. Giriş yapın.', bad: 'E-posta veya şifre hatalı.', err: 'Tarayıcı kayda izin vermedi. Sayfayı https ile açın.', out: 'Çıkış yap', reset: 'Demoyu sıfırla', close: 'Kapat' },
        en: { h: 'The Matura, without the panic.', sub: 'Theory, tests, essay practice and a full simulation in one calm place.', login: 'Log in', signup: 'Sign up', demo: 'Try the demo', guest: 'Browse as a guest', try: 'Try one question', ok: 'Correct! 4! = 24.', no: 'Not that one. Try again.', what: 'What you get inside', f: [['Theory', 'Short lessons with worked examples.'], ['Tests', '15, 30 or 45 questions, untimed.'], ['Essay', 'Checks length and structure.'], ['Simulation', '240 minutes, OMR sheet and printing.']], subj: 'Subjects', end: 'Sit down, grab a coffee and start.', name: 'Full name', mail: 'Email', pass: 'Password (at least 6 characters)', local: 'Your profile is stored only on this device.', exists: 'That email already has a profile. Log in.', bad: 'Wrong email or password.', err: 'The browser blocked saving. Open the page over https.', out: 'Log out', reset: 'Reset demo', close: 'Close' }
    };
    const L = () => TXT[state.uiLang] || TXT.mk;
    const ACC = 'maturko_accounts', SES = 'maturko_session';
    const get = k => { try { return localStorage.getItem(k); } catch { return null; } };
    const put = (k, v) => { try { localStorage.setItem(k, v); } catch {} };
    const accounts = () => { try { return JSON.parse(get(ACC)) || {}; } catch { return {}; } };
    const primary = 'px-5 py-3 rounded-lg bg-sage hover:bg-sageDark text-white text-sm font-medium transition-colors';
    const secondary = 'px-5 py-3 rounded-lg border border-ink/30 bg-creamSoft hover:border-sage text-ink text-sm font-medium transition-colors';
    let pick = null;

    function landing() {
        const s = L(), letters = state.uiLang === 'mk' ? ['А', 'Б', 'В', 'Г'] : ['A', 'B', 'C', 'D'];
        return `
    <header class="w-full max-w-5xl mx-auto px-5 py-5 flex flex-wrap items-center justify-between gap-3">
      <span class="font-display-cafe font-black text-xl">Матурко</span>
      <nav class="flex flex-wrap items-center gap-1 text-xs">
        ${['mk', 'sq', 'tr', 'en'].map(c => `<button onclick="setUiLang('${c}')" class="px-2 py-1 rounded ${state.uiLang === c ? 'bg-sageMist font-semibold' : 'text-inkSoft'}">${c.toUpperCase()}</button>`).join('')}
        <button onclick="lpAuth('login')" class="ml-3 px-3 py-2 text-sm font-medium hover:text-sage">${s.login}</button>
        <button onclick="lpAuth('signup')" class="px-4 py-2 rounded-lg bg-sage hover:bg-sageDark text-white text-sm font-medium">${s.signup}</button>
      </nav>
    </header>
    <main class="w-full max-w-5xl mx-auto px-5">
      <section class="grid md:grid-cols-2 gap-10 items-center py-8 md:py-16">
        <div>
          <h1 class="font-display-cafe font-black text-4xl sm:text-6xl leading-[1.1]">${s.h}</h1>
          <p class="mt-5 text-lg text-inkSoft max-w-md">${s.sub}</p>
          <div class="mt-7 flex flex-wrap gap-3">
            <button onclick="lpAuth('signup')" class="${primary}">${s.signup}</button>
            <button onclick="lpDemo()" class="${secondary}">${s.demo}</button>
          </div>
          <button onclick="lpGuest()" class="mt-4 text-sm text-inkSoft underline">${s.guest}</button>
        </div>
        <div>${renderCafeStudySvg()}</div>
      </section>

      <section class="bg-creamSoft border border-rule rounded-2xl p-6 sm:p-8 max-w-2xl mx-auto">
        <h2 class="font-editorial text-xl font-semibold">${s.try}</h2>
        <p class="mt-2">${escapeHtml(getLocalizedField(getQuestion('math_q16').prompt))}</p>
        <div class="mt-5 flex flex-wrap gap-5">
          ${[16, 12, 24, 4].map((n, i) => `<button onclick="lpPick(${n})" class="flex items-center gap-2"><span class="w-10 h-10 rounded-full border-2 border-ink flex items-center justify-center text-sm font-semibold ${pick === n ? 'bg-ink text-creamSoft' : ''}">${letters[i]}</span>${n}</button>`).join('')}
        </div>
        <p class="mt-4 min-h-[1.5rem] text-sm font-semibold text-sageDark" aria-live="polite">${pick === null ? '' : pick === 24 ? s.ok : s.no}</p>
      </section>

      <section class="py-16 grid md:grid-cols-12 gap-8">
        <h2 class="md:col-span-4 font-display-cafe font-bold text-2xl">${s.what}</h2>
        <dl class="md:col-span-8 divide-y divide-rule border-y border-rule">
          ${s.f.map(([a, b]) => `<div class="py-4 grid sm:grid-cols-3 gap-1"><dt class="font-editorial font-semibold text-lg">${a}</dt><dd class="sm:col-span-2 text-inkSoft">${b}</dd></div>`).join('')}
        </dl>
        <h2 class="md:col-span-4 font-display-cafe font-bold text-2xl">${s.subj}</h2>
        <ul class="md:col-span-8 flex flex-wrap gap-2">
          ${SUBJECTS.map(x => `<li class="px-4 py-2 rounded-full bg-sageMist text-sm">${escapeHtml(getLocalizedField(x.names))}</li>`).join('')}
        </ul>
      </section>
    </main>
    <footer class="bg-sage text-white text-center px-5 py-14">
      <p class="font-display-cafe font-bold text-2xl">${s.end}</p>
      <div class="mt-6 flex flex-wrap justify-center gap-3">
        <button onclick="lpAuth('signup')" class="${secondary}">${s.signup}</button>
        <button onclick="lpDemo()" class="px-5 py-3 rounded-lg border border-white/60 text-sm font-medium">${s.demo}</button>
      </div>
    </footer>`;
    }

    const dlg = document.createElement('dialog');
    dlg.className = 'm-auto w-[92%] max-w-sm rounded-xl p-0 bg-creamSoft text-ink border border-ink/20 backdrop:bg-ink/40';
    document.body.appendChild(dlg);
    const head = title => `<div class="bg-sage text-white px-5 py-3 flex justify-between"><h3 class="font-display-cafe font-bold text-sm">${title}</h3><button type="button" aria-label="${L().close}" onclick="this.closest('dialog').close()">✕</button></div>`;
    const input = (name, type, label, extra = '') => `<label class="block text-xs font-medium">${label}<input name="${name}" type="${type}" required ${extra} class="mt-1 w-full px-3 py-2 rounded-lg bg-cream border border-rule text-sm focus:outline-none focus:border-sage"></label>`;

    window.lpAuth = mode => {
        const s = L(), up = mode === 'signup';
        dlg.innerHTML = `${head(up ? s.signup : s.login)}
      <form class="p-5 space-y-3">
        ${up ? input('name', 'text', s.name, 'autocomplete="name"') : ''}
        ${input('email', 'email', s.mail, 'autocomplete="email"')}
        ${input('password', 'password', s.pass, `minlength="6" autocomplete="${up ? 'new' : 'current'}-password"`)}
        <p class="err text-xs text-rose-700" role="alert"></p>
        <button class="w-full ${primary}">${up ? s.signup : s.login}</button>
        <button type="button" onclick="lpAuth('${up ? 'login' : 'signup'}')" class="w-full text-xs text-sage underline">${up ? s.login : s.signup}</button>
        <p class="text-xs text-inkSoft text-center">${s.local}</p>
      </form>`;
        dlg.querySelector('form').onsubmit = async e => {
            e.preventDefault();
            const d = Object.fromEntries(new FormData(e.target));
            const email = d.email.trim().toLowerCase();
            const fail = m => { e.target.querySelector('.err').textContent = m; };
            try {
                const bytes = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(email + ':' + d.password));
                const hash = Array.from(new Uint8Array(bytes), b => b.toString(16).padStart(2, '0')).join('');
                const all = accounts();
                if (up) {
                    if (all[email]) return fail(s.exists);
                    const old = state.personalProfile;
                    const keep = (old.email || '').toLowerCase() === email;
                    const profile = keep ? { ...old, name: d.name.trim() } : { id: 'personal', name: d.name.trim(), email, completedTopics: [], savedTests: [], savedEssays: [], savedSimulations: [] };
                    all[email] = { hash, profile };
                    localStorage.setItem(ACC, JSON.stringify(all));
                } else if (!all[email] || all[email].hash !== hash) return fail(s.bad);
                state.personalProfile = all[email].profile;
                enter('personal', email);
            } catch { fail(s.err); }
        };
        if (!dlg.open) dlg.showModal();
    };

    // Чисти ги одговорите и есејот од претходниот корисник
    const clearWork = () => Object.assign(state, { essayTitle: '', essayText: '', essayFeedback: null, essayEditingId: null, testAnswers: {}, simAnswers: {}, simEssayText: '' });

    function enter(mode, session) {
        stopSimTimer();
        clearWork();
        state.activeMode = mode;
        state.view = 'home';
        put(SES, session);
        persistProfileData();
        dlg.close();
        render();
        scrollTo(0, 0);
    }
    window.lpDemo = () => enter('demo', 'demo');
    window.lpGuest = () => enter('guest', 'guest');
    window.lpPick = n => { pick = n; render(); };
    window.lpOut = () => {
        put(SES, '');
        state.activeMode = 'guest';
        state.view = 'landing';
        clearWork();
        dlg.close();
        persistProfileData();
        render();
        scrollTo(0, 0);
    };
    window.lpReset = () => { state.demoProfile = createDefaultDemoProfile(); enter('demo', 'demo'); };

    const appRender = render;
    render = () => {
        if (state.view !== 'landing') return appRender();
        document.getElementById('app-shell').innerHTML = landing();
    };

    const appPersist = persistProfileData;
    persistProfileData = () => {
        appPersist();
        const all = accounts(), email = get(SES);
        if (state.activeMode === 'personal' && all[email]) {
            all[email].profile = state.personalProfile;
            put(ACC, JSON.stringify(all));
        }
    };

    // Старото копче за профил сега отвора најава или одјава
    const appModal = openModal;
    openModal = m => {
        if (m !== 'account') return appModal(m);
        if (state.activeMode === 'guest') return lpAuth('login');
        const s = L();
        dlg.innerHTML = `${head(escapeHtml(getActiveProfile().name))}
      <div class="p-5 space-y-3">
        ${state.activeMode === 'demo' ? `<button onclick="lpReset()" class="w-full ${secondary}">${s.reset}</button>` : ''}
        <button onclick="lpOut()" class="w-full ${primary}">${s.out}</button>
      </div>`;
        dlg.showModal();
    };

    const session = get(SES);
    if (!session) state.view = 'landing';
    else if (session === 'demo' || session === 'guest') state.activeMode = session;
    else if (accounts()[session]) { state.activeMode = 'personal'; state.personalProfile = accounts()[session].profile; }
    else state.view = 'landing';
})();