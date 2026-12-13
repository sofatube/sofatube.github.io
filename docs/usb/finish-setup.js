/*
 * The rest of an Android TV's setup, over the same ADB connection the USB
 * page installs with (0.9.8 prototype, docs/research/web-setup-098.md).
 * Without it the person goes through the TV's menus after the install:
 *
 *   - Sofa Tube's accessibility service ("whole-TV remote"): Settings →
 *     Accessibility → Sofa Tube → On, then a warning to accept;
 *   - "Install unknown apps" for Sofa Tube (its own updates):
 *     Settings → Apps → Special app access → Install unknown apps;
 *   - "Display over other apps" (notes over other apps);
 *   - WRITE_SECURE_SETTINGS: no menu at all. With it Sofa Tube turns its
 *     own accessibility service on again when the TV stops it (TCL's
 *     T-Guard does after a crash or an update, docs/steps/fix-a11y.md);
 *     today only the advanced mode can give it.
 *
 * Each is one shell command an `adb` user may run (pm grant works for
 * "development" permissions, appops and secure settings are the shell's).
 * The page asks nothing more on the TV than "Allow USB debugging?".
 *
 * Plain module: the page (browser) and the tests (Node) run the same code;
 * `sh(command)` → the command's output text.
 */

export const PKG = 'io.github.sofatube.tv';
export const A11Y_CLASS = 'dev.cobalt.ytx.YtxAccessibilityService';
const SECURE = 'android.permission.WRITE_SECURE_SETTINGS';
export const OPS = ['REQUEST_INSTALL_PACKAGES', 'SYSTEM_ALERT_WINDOW'];

/** a shell word in single quotes (component names may hold '$') */
export function quote(s) {
  return "'" + String(s).replace(/'/g, "'\\''") + "'";
}

/** the services in a enabled_accessibility_services value ('null' = none) */
export function services(setting) {
  const v = String(setting || '').trim();
  if (!v || v === 'null') return [];
  return v.split(':').filter(Boolean);
}

/** the setting with `comp` added once, others kept in their order */
export function withService(setting, comp) {
  const list = services(setting).filter((s) => s !== comp);
  return [...list, comp].join(':');
}

/** the setting without `comp` */
export function withoutService(setting, comp) {
  return services(setting)
    .filter((s) => s !== comp)
    .join(':');
}

/**
 * Is `comp` both enabled and bound, from `dumpsys accessibility`? Android
 * lists bound services by label only, so: ours is enabled, and as many
 * services are bound as are enabled.
 */
export function boundFrom(dump, comp) {
  const text = String(dump || '');
  const enabled = /Enabled services:\{(\{[^\n]*\})\}/.exec(text);
  if (!enabled || !enabled[1].includes(comp)) return false;
  const nEnabled = (enabled[1].match(/\{[^{}]+\}/g) || []).length;
  const bound = /Bound services:\{([^\n]*)\}/.exec(text);
  const nBound = bound ? (bound[1].match(/Service\[/g) || []).length : 0;
  return nBound >= nEnabled;
}

/** "granted" from `dumpsys package` for the permission */
export function grantedFrom(dump, perm = SECURE) {
  return new RegExp(perm.replace(/\./g, '\\.') + ': granted=true').test(
    String(dump || '')
  );
}

/** the mode of an op from `appops get` ("allow", "default", ...) */
export function opModeFrom(text, op) {
  const m = new RegExp(op + ': (\\w+)').exec(String(text || ''));
  return m ? m[1] : 'default';
}

/** the installed version name, or '' (from `dumpsys package`) */
export function versionFrom(dump) {
  const m = /versionName=(\S+)/.exec(String(dump || ''));
  return m ? m[1] : '';
}

/** what the TV has now: what finishSetup changes, and undo() puts back */
export async function snapshot(sh, pkg = PKG) {
  const pkgDump = await sh(`dumpsys package ${pkg}`);
  const out = {
    version: versionFrom(pkgDump),
    secure: grantedFrom(pkgDump),
    a11y: (
      await sh('settings get secure enabled_accessibility_services')
    ).trim(),
    a11yOn: (await sh('settings get secure accessibility_enabled')).trim(),
    ops: {}
  };
  for (const op of OPS)
    // eslint-disable-next-line no-await-in-loop -- one shell after another
    out.ops[op] = opModeFrom(await sh(`appops get ${pkg} ${op}`), op);
  return out;
}

/** shell output that is an error (pm and appops print nothing on success) */
const failed = (text) =>
  /exception|error|unknown|not allowed|denied/i.test(String(text || ''));

/**
 * Sets everything up. Each part is tried even if another fails.
 * @param {(cmd: string) => Promise<string>} sh
 * @param {object} [o]
 * @param {string} [o.pkg]
 * @param {(ms: number) => Promise<void>} [o.sleep]
 * @param {(part: string, result: string) => void} [o.onPart]
 * @param {() => Promise<any>} [o.open] opens Sofa Tube (see below)
 * @returns {Promise<{before: object, parts: Record<string, string>}>}
 *   parts: secure/updates/overlay → 'ok' | 'already' | error text;
 *   a11y → 'bound' | 'on' (set, not bound yet) | error text
 */
export async function finishSetup(sh, o = {}) {
  const pkg = o.pkg || PKG;
  const sleep = o.sleep || ((ms) => new Promise((r) => setTimeout(r, ms)));
  const part = o.onPart || (() => {});
  const before = await snapshot(sh, pkg);
  const parts = {};
  const run = async (name, already, cmd) => {
    if (already) parts[name] = 'already';
    else {
      const text = (await sh(cmd + ' 2>&1')).trim();
      parts[name] = failed(text) ? text.slice(0, 160) : 'ok';
    }
    part(name, parts[name]);
  };
  await run('secure', before.secure, `pm grant ${pkg} ${SECURE}`);
  await run(
    'updates',
    before.ops.REQUEST_INSTALL_PACKAGES === 'allow',
    `appops set ${pkg} REQUEST_INSTALL_PACKAGES allow`
  );
  await run(
    'overlay',
    before.ops.SYSTEM_ALERT_WINDOW === 'allow',
    `appops set ${pkg} SYSTEM_ALERT_WINDOW allow`
  );
  // Android ends Sofa Tube's process when "Install unknown apps" changes
  // (exit-info "REQUEST_INSTALL_PACKAGES changed", TCL 2026-12-10), and the
  // TCL then refuses to start its accessibility service ("forbid restart"):
  // so Sofa Tube is opened after the app ops and before the service.
  if (o.open) {
    await o.open();
    await sleep(3000);
  }
  parts.a11y = await turnOnA11y(sh, before, pkg, sleep);
  part('a11y', parts.a11y);
  return { before, parts };
}

/**
 * The accessibility service on and bound. Listed but not bound (a TV that
 * stopped it): off, 2 s, on again, which makes Android bind it (as
 * YtxA11yHealth.adbToggle does). Not bound 5 s after it was turned on: once
 * more off and on. The TCL refused the first bind in the test of
 * 2026-12-10 (T-Guard's auto-start block while Sofa Tube's process was
 * starting); the second one is the person's own "off and on".
 */
async function turnOnA11y(sh, before, pkg, sleep) {
  const comp = pkg + '/' + A11Y_CLASS;
  const isBound = async () =>
    boundFrom(await sh('dumpsys accessibility'), comp);
  const off = withoutService(before.a11y, comp);
  const turnOff = async () => {
    await sh(
      off
        ? 'settings put secure enabled_accessibility_services ' + quote(off)
        : 'settings delete secure enabled_accessibility_services'
    );
    await sleep(2000);
  };
  const turnOn = async () =>
    (
      await sh(
        'settings put secure enabled_accessibility_services ' +
          quote(withService(before.a11y, comp)) +
          ' 2>&1; settings put secure accessibility_enabled 1 2>&1'
      )
    ).trim();
  const waitBound = async () => {
    for (let i = 0; i < 10; i++) {
      // eslint-disable-next-line no-await-in-loop -- Android binds within seconds
      if (await isBound()) return true;
      // eslint-disable-next-line no-await-in-loop -- see above
      await sleep(500);
    }
    return false;
  };
  const listed = services(before.a11y).includes(comp);
  if (listed && before.a11yOn === '1' && (await isBound())) return 'bound';
  if (listed) await turnOff();
  const text = await turnOn();
  if (failed(text)) return text.slice(0, 160);
  if (await waitBound()) return 'bound';
  await turnOff();
  await turnOn();
  return (await waitBound()) ? 'bound' : 'on';
}

/** the commands that put a snapshot back (tests on a real TV) */
export function undoCommands(before, pkg = PKG) {
  const c = [];
  if (!before.secure)
    c.push(`pm revoke ${pkg} android.permission.WRITE_SECURE_SETTINGS`);
  for (const op of OPS) c.push(`appops set ${pkg} ${op} ${before.ops[op]}`);
  c.push(
    services(before.a11y).length
      ? 'settings put secure enabled_accessibility_services ' +
          quote(before.a11y)
      : 'settings delete secure enabled_accessibility_services'
  );
  if (/^[01]$/.test(before.a11yOn))
    c.push('settings put secure accessibility_enabled ' + before.a11yOn);
  return c;
}

/** the page's words for the parts (EN, AR) */
const I = (x) => '⁨' + x + '⁩';
export const FT = {
  en: {
    finishing: 'Setting up Sofa Tube on the TV (no menus to open)…',
    same: (v) =>
      `Sofa Tube ${v} is already on the box: nothing to send, setting it up.`,
    parts: {
      a11y: 'Whole-TV remote (accessibility service)',
      secure: 'Turns the whole-TV remote back on by itself',
      updates: 'Installs its own updates',
      overlay: 'Shows notes over other apps'
    },
    ok: 'done',
    bad: 'not done: you can turn it on later in Sofa Tube’s settings'
  },
  ar: {
    finishing: 'جارٍ إعداد صوفا تيوب على التلفاز (دون فتح أي قائمة)…',
    same: (v) =>
      `صوفا تيوب ${I(v)} موجود على الجهاز: لا حاجة إلى إرساله، جارٍ إعداده.`,
    parts: {
      a11y: 'جهاز التحكم في التلفاز كله (خدمة إمكانية الوصول)',
      secure: 'يعيد تشغيل جهاز التحكم في التلفاز كله بنفسه',
      updates: 'يثبّت تحديثاته بنفسه',
      overlay: 'يعرض الملاحظات فوق التطبيقات الأخرى'
    },
    ok: 'تم',
    bad: 'لم يُنفَّذ: يمكنك تفعيله لاحقًا من إعدادات صوفا تيوب'
  }
};

/** one line per part, in the page's language */
export function partsText(parts, lang) {
  const t = FT[lang] || FT.en;
  return Object.keys(t.parts)
    .filter((k) => k in parts)
    .map(
      (k) =>
        t.parts[k] +
        ': ' +
        (/^(?:ok|already|bound|on)$/.test(parts[k]) ? t.ok : t.bad)
    )
    .join('\n');
}
