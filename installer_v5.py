import os
import re
import struct
import sys
import tkinter as tk
from tkinter import filedialog, messagebox

CHEAT_PANEL_V5 = r"""
<script type="module" id="dt-megamod-v5">
(() => {
  const CFG_KEY = "dt_m3_v5";
  let rt = null;
  let freezeBudgetVal = null;
  let freezeResearchVal = null;
  let autoInstantDev = false;
  let forceTenStars = false;
  let unlockAllYear = false;
  let zeroDeviceCost = false;
  let freeShops = false;
  let freeMarketing = false;
  let zeroExpenses = false;
  globalThis.__dtForceTenStars = false;
  globalThis.__dtUnlockAllYear = false;

  const I18N = {
    ru: {
      fab: "✦ Чит-панель [F2]",
      fabTip: "Открыть или скрыть Material 3 Чит-панель v5 (F2 / Insert)",
      searchPh: "Поиск функции (напр. 2008, звёзды, деньги, конкуренты)...",
      tabs: { res:"Главная", dev:"Разработка", mydev:"Мои девайсы", tech:"Исследования", market:"Рынок", social:"Соцсети/ОС", world:"Офис/Мир", vars:"Переменные" },
      hdrPresets:"Быстрые пресеты", autosave:"Автосохранение",
      pGod:"✦ Бог рынка", pEasy:"Лёгкий старт", pReset:"Сброс",
      hdrBudget:"Деньги (Budget)", set:"Задать", sumPh:"Сумма", swFreezeBudget:"Заморозить деньги",
      hdrRes:"Очки исследований", swFreezeRes:"Бесконечные исследования",
      hdrFans:"Фанаты и Банк", loanZero:"Кредит = 0", swZeroExp:"Всегда 0 налогов и зарплат",
      hdrDev:"Мгновенная разработка и 10/10", finishNow:"Завершить сейчас", tenNow:"10/10 сейчас",
      swAutoDev:"Авто-мгновенная разработка", swForceStars:"Любой девайс получает 10 из 10 звёзд",
      hdrLimits:"Снятие лимитов редактора (2008+)", unlock:"Анлок", unlockEditor:"Открыть стили/опции редактора",
      swUnlockYear:"Все компоненты будущего с 2008 года", swZeroCost:"Бесплатная себестоимость устройства ($0)",
      hdrBubbles:"Убавить пузырьки (остаток)", bDes:"Дизайн", bTech:"Техн.", bBugs:"Баги", bEng:"Инжен.",
      hdrMyDev:"Редактор выпущенных устройств", refresh:"Обновить", allHits:"Все хиты",
      hdrAllTech:"Все исследования (506 шт.)", unlockAllTech:"Открыть ВСЕ на макс.", freeTech:"Всё по 0$",
      hdrPickTech:"Выбор и прокачка", namesHint:"Названия из меню", techFilterPh:"Поиск по названию, ID или 'не' (непрокачанные)...",
      hdrShopStock:"Магазины и Акции", m10shop:"+10M маг.", p50shop:"+50 маг.", upg100:"Апгрейд 100",
      stock0:"Акции за 0$", p1000stock:"+1000 акций", m10rd:"+10M R&D", swFreeShops:"Бесплатные магазины и апгрейды",
      hdrComp:"Управление конкурентами", nerfComp:"Ослабить конкурентов (÷10)", crushComp:"Сбить всех до 1", top20:"Топ-20",
      hdrSocial:"Соцсети, ОС и Презентации", viralSocial:"Вирусный буст соцсетей", os100:"ОС = 100★",
      pres100:"Преза = 100", presFans:"+1M фанатов", award10:"Награды x10",
      hdrMkt:"Маркетинг", hype100:"Хайп = 100", aud1m:"+1M охват", swFreeMkt:"Бесплатный маркетинг (скидка 100%)",
      hdrStats:"Живая статистика компании", stDate:"Дата", stShops:"Магазины / Страны", stShopEarn:"Доход магазинов",
      stOsPres:"ОС / Презентация", stExp:"Налоги / Зарплаты", stLoan:"Кредитный долг",
      hdrOffice:"Перки, Навыки и Персонал", allPerks:"Все 40 перков", maxSkills:"Навыки = 100", addStaff:"+20 всех",
      p10slots:"+10 мест", allOffices:"Все офисы", depts10:"Отделы 10 ур.",
      hdrSpeed:"Скорость игры и Время", p1m:"+1 мес.", p1y:"+1 год", m1y:"-1 год",
      hdrVars:"Инспектор globalVars", vSearchPh:"Фильтр (напр. Rating, Office)...", vNamePh:"Имя", vValPh:"Значение",
      cats: ["Смартфоны","Планшеты","Ноутбуки","Умные часы","Наушники","Телевизоры","Самокаты","Клавиатуры","Консоли","VR-гарнитуры","CPU Смартфоны","CPU Ноутбуки","Видеокарты (GPU)"],
      noGame:"Загрузите игру для просмотра", noDevs:"В этой категории пока нет выпущенных устройств",
      tGod:"✦ Режим «Бог рынка» активирован!", tEasy:"✓ Пресет «Лёгкий старт» применён!", tReset:"✓ Все тумблеры сброшены",
      tYearOn:"✓ Все компоненты 2008–2030+ открыты!", tYearOff:"Фильтр по году возвращён",
      tDevDone:"✓ Этап разработки завершён!", tTen:"✓ Оценки выставлены на 10/10!", tLoan:"✓ Кредит погашен!",
      tLang:"✓ Язык переключён: Русский", lvl:"Уровень", maxBtn:"Макс", soldLbl:"Прод"
    },
    en: {
      fab: "✦ Cheat Panel [F2]",
      fabTip: "Toggle Material 3 Cheat Panel v5 (F2 / Insert)",
      searchPh: "Search feature (e.g. 2008, stars, budget, rivals)...",
      tabs: { res:"Home", dev:"Development", mydev:"My Devices", tech:"Research", market:"Market", social:"Social/OS", world:"Office/World", vars:"Variables" },
      hdrPresets:"Quick Presets", autosave:"Auto-save",
      pGod:"✦ Market God", pEasy:"Easy Start", pReset:"Reset",
      hdrBudget:"Money (Budget)", set:"Set", sumPh:"Amount", swFreezeBudget:"Freeze money",
      hdrRes:"Research Points", swFreezeRes:"Infinite research points",
      hdrFans:"Fans & Bank", loanZero:"Loan = 0", swZeroExp:"Always 0 taxes & salaries",
      hdrDev:"Instant Dev & 10/10 Rating", finishNow:"Finish now", tenNow:"Set 10/10",
      swAutoDev:"Auto instant development", swForceStars:"Every device gets 10/10 stars",
      hdrLimits:"Editor Unlocker (2008+)", unlock:"Unlock", unlockEditor:"Unlock editor styles & colors",
      swUnlockYear:"All future components from 2008", swZeroCost:"Zero device unit cost ($0)",
      hdrBubbles:"Subtract Bubbles (Remaining)", bDes:"Design", bTech:"Tech", bBugs:"Bugs", bEng:"Eng.",
      hdrMyDev:"Released Devices Editor", refresh:"Refresh", allHits:"Make All Hits",
      hdrAllTech:"All Research (506 items)", unlockAllTech:"Unlock ALL to Max", freeTech:"All Cost $0",
      hdrPickTech:"Browse & Upgrade", namesHint:"Live menu names", techFilterPh:"Filter by name, ID, or 'no' (not maxed)...",
      hdrShopStock:"Shops & Stocks", m10shop:"+10M shops", p50shop:"+50 shops", upg100:"Upgrade 100",
      stock0:"Stocks $0", p1000stock:"+1000 stocks", m10rd:"+10M R&D", swFreeShops:"Free shops & upgrades",
      hdrComp:"Competitors Control", nerfComp:"Weaken rivals (÷10)", crushComp:"Crush rivals to 1", top20:"Top 20",
      hdrSocial:"Social Media, OS & Events", viralSocial:"Viral social boost", os100:"OS = 100★",
      pres100:"Pres. = 100", presFans:"+1M pres. fans", award10:"Awards x10",
      hdrMkt:"Marketing", hype100:"Hype = 100", aud1m:"+1M audience", swFreeMkt:"Free marketing (100% off)",
      hdrStats:"Live Company Stats", stDate:"Date", stShops:"Shops / Countries", stShopEarn:"Shops Revenue",
      stOsPres:"OS / Presentation", stExp:"Taxes / Salaries", stLoan:"Bank Loan",
      hdrOffice:"Perks, Skills & Staff", allPerks:"All 40 Perks", maxSkills:"Skills = 100", addStaff:"+20 All Staff",
      p10slots:"+10 slots", allOffices:"All offices", depts10:"Depts Lv.10",
      hdrSpeed:"Game Speed & Date", p1m:"+1 mo.", p1y:"+1 yr.", m1y:"-1 yr.",
      hdrVars:"globalVars Inspector", vSearchPh:"Filter (e.g. Rating, Office)...", vNamePh:"Name", vValPh:"Value",
      cats: ["Smartphones","Tablets","Laptops","Smartwatches","Headphones","TVs","Scooters","Keyboards","Consoles","VR Headsets","Smartphone CPUs","Laptop CPUs","GPUs"],
      noGame:"Load or start a game first", noDevs:"No released devices in this category yet",
      tGod:"✦ Market God mode activated!", tEasy:"✓ Easy Start preset applied!", tReset:"✓ All toggles reset",
      tYearOn:"✓ All 2008–2030+ components unlocked!", tYearOff:"Year filter restored",
      tDevDone:"✓ Development stage finished!", tTen:"✓ Critic scores set to 10/10!", tLoan:"✓ Bank loan cleared!",
      tLang:"✓ Language switched: English", lvl:"Level", maxBtn:"Max", soldLbl:"Sold"
    }
  };

  const THEMES = {
    blue:    { p: "#a8c7fa", onP: "#062e6f", pCont: "#0842a0", onPCont: "#d3e3fd" },
    violet:  { p: "#d0bcff", onP: "#381e72", pCont: "#4f378b", onPCont: "#eaddff" },
    emerald: { p: "#6dd58c", onP: "#0a3818", pCont: "#0f5223", onPCont: "#c4eed0" },
    amber:   { p: "#ffb77c", onP: "#4d2700", pCont: "#6e3900", onPCont: "#ffdcbe" },
    rose:    { p: "#ffb1c8", onP: "#5e1133", pCont: "#7b2949", onPCont: "#ffd9e2" }
  };

  const loadCfg = () => {
    try { return JSON.parse(localStorage.getItem(CFG_KEY) || "{}"); }
    catch (e) { return {}; }
  };
  const saveCfg = (patch) => {
    try { localStorage.setItem(CFG_KEY, JSON.stringify({ ...loadCfg(), ...patch })); }
    catch (e) {}
  };

  let curLang = loadCfg().lang === "en" ? "en" : "ru";
  const T = () => I18N[curLang] || I18N.ru;

  const applyPerTick = () => {
    if (!rt || !rt.globalVars) return;
    const gv = rt.globalVars;
    if (freezeBudgetVal !== null && gv.Budget < freezeBudgetVal) gv.Budget = freezeBudgetVal;
    if (freezeResearchVal !== null && gv.ResearchCoins < freezeResearchVal) gv.ResearchCoins = freezeResearchVal;
    if (autoInstantDev) {
      if (gv.BubblesDesign > 0) gv.BubblesDesign = 0;
      if (gv.BubblesTechnology > 0) gv.BubblesTechnology = 0;
      if (gv.BubblesBugs > 0) gv.BubblesBugs = 0;
      if (gv.BubblesEngineers > 0) gv.BubblesEngineers = 0;
    }
    if (forceTenStars) {
      gv.ReviewRating_1 = 10; gv.ReviewRating_2 = 10;
      gv.ReviewRating_3 = 10; gv.ReviewRating_4 = 10;
    }
    if (zeroDeviceCost) {
      if (gv.DeviceCostPrice > 0) gv.DeviceCostPrice = 0;
      if (gv.DeviceCostPrice_Gamepad > 0) gv.DeviceCostPrice_Gamepad = 0;
    }
    if (freeShops) {
      if (gv.ShopsAddNewTotalPrice > 0) gv.ShopsAddNewTotalPrice = 0;
      if (gv.ShopsUpgrade_Price > 0) gv.ShopsUpgrade_Price = 0;
    }
    if (freeMarketing) {
      if (gv.Marketing_TotalCost > 0) gv.Marketing_TotalCost = 0;
      gv.Marketing_Discount = 100;
    }
    if (zeroExpenses) {
      if (gv.TaxesExpences > 0) gv.TaxesExpences = 0;
      if (gv.SalaryExpences > 0) gv.SalaryExpences = 0;
    }
  };

  const hookRuntime = (runtime) => {
    if (rt) return;
    rt = runtime;
    window.__c3Runtime = runtime;
    const cfg = loadCfg();
    if (cfg.freezeBudget && rt.globalVars) freezeBudgetVal = Math.max(Number(cfg.freezeBudgetVal) || 0, Number(rt.globalVars.Budget) || 0);
    if (cfg.freezeResearch && rt.globalVars) freezeResearchVal = Math.max(Number(cfg.freezeResearchVal) || 0, Number(rt.globalVars.ResearchCoins) || 0);
    if (cfg.zeroExpenses) zeroExpenses = true;
    if (cfg.autoInstantDev) autoInstantDev = true;
    if (cfg.forceTenStars) { forceTenStars = true; globalThis.__dtForceTenStars = true; }
    if (cfg.unlockAllYear) { unlockAllYear = true; globalThis.__dtUnlockAllYear = true; }
    if (cfg.zeroDeviceCost) zeroDeviceCost = true;
    if (cfg.freeShops) freeShops = true;
    if (cfg.freeMarketing) freeMarketing = true;
    if (cfg.timeScale) { try { rt.timeScale = Number(cfg.timeScale) || 1; } catch (e) {} }
    syncControls();
    if (typeof rt.addEventListener === "function") {
      try { rt.addEventListener("tick", () => applyPerTick()); } catch (e) {}
    }
    setInterval(() => {
      applyPerTick();
      cacheResearchNames();
      updateDisplay();
    }, 150);
  };

  if (typeof self.runOnStartup === "function") self.runOnStartup((runtime) => hookRuntime(runtime));
  const waitRt = setInterval(() => {
    if (rt) { clearInterval(waitRt); return; }
    if (window.c3_runtimeInterface && window.c3_runtimeInterface._localRuntime) hookRuntime(window.c3_runtimeInterface._localRuntime);
    else if (globalThis.runtime) hookRuntime(globalThis.runtime);
  }, 400);

  const style = document.createElement("style");
  style.textContent = `
    :root {
      --m3-bg: #111318; --m3-surf: #191c22; --m3-surf-hi: #232730; --m3-surf-top: #2c313c;
      --m3-outline: #3f4654; --m3-text: #e3e2e6; --m3-muted: #9da4b4;
      --m3-p: #a8c7fa; --m3-on-p: #062e6f; --m3-p-cont: #0842a0; --m3-on-p-cont: #d3e3fd;
    }
    #dt-m3-panel.light {
      --m3-bg: #f8f9fc; --m3-surf: #eff1f7; --m3-surf-hi: #e3e7f0; --m3-surf-top: #d6dce8;
      --m3-outline: #b8c0d0; --m3-text: #1a1c20; --m3-muted: #525866;
    }
    #dt-m3-fab {
      position: fixed; top: 12px; right: 12px; z-index: 999999; overflow: hidden;
      background: var(--m3-p-cont); color: var(--m3-on-p-cont);
      border: 1px solid rgba(255,255,255,0.16); border-radius: 16px;
      padding: 8px 14px; font: 600 12.5px/1.2 "Segoe UI", Roboto, system-ui, sans-serif;
      cursor: pointer; box-shadow: 0 4px 14px rgba(0,0,0,0.4);
      transition: transform .22s cubic-bezier(.34,1.56,.64,1), box-shadow .22s, filter .2s, background .25s, color .25s;
      user-select: none; animation: m3FabPulse 3.2s ease-in-out infinite;
    }
    #dt-m3-fab:hover { transform: translateY(-2px) scale(1.03); filter: brightness(1.14); box-shadow: 0 8px 22px rgba(0,0,0,0.52); }
    #dt-m3-fab:active { transform: scale(0.95); }
    @keyframes m3FabPulse {
      0%, 100% { box-shadow: 0 4px 14px rgba(0,0,0,0.4), 0 0 0 0 rgba(168,199,250,0.28); }
      50% { box-shadow: 0 6px 18px rgba(0,0,0,0.45), 0 0 0 6px rgba(168,199,250,0); }
    }
    #dt-m3-panel {
      position: fixed; top: 56px; right: 12px; z-index: 999999;
      width: 475px; max-height: 86vh; display: flex; flex-direction: column;
      background: var(--m3-bg); color: var(--m3-text);
      border: 1px solid var(--m3-outline); border-radius: 24px;
      font: 13px/1.4 "Segoe UI", Roboto, system-ui, sans-serif;
      box-shadow: 0 18px 48px rgba(0,0,0,0.65); overflow: hidden; user-select: none;
      opacity: 0; pointer-events: none; transform: translateY(-14px) scale(0.93);
      transform-origin: top right;
      transition: opacity .24s cubic-bezier(.2,0,0,1), transform .28s cubic-bezier(.2,0,0,1), background .25s, color .25s, border-color .25s;
    }
    #dt-m3-panel.open { opacity: 1; pointer-events: auto; transform: translateY(0) scale(1); }
    .m3-top {
      display: flex; align-items: center; justify-content: space-between; gap: 6px;
      padding: 12px 14px 8px; background: var(--m3-surf); cursor: move; flex-shrink: 0;
    }
    .m3-title { font-size: 14px; font-weight: 700; color: var(--m3-p); }
    .m3-top-actions { display: flex; align-items: center; gap: 5px; }
    .m3-dot { width: 13px; height: 13px; border-radius: 50%; border: 2px solid transparent; cursor: pointer; transition: transform .15s; }
    .m3-dot:hover { transform: scale(1.2); }
    .m3-dot.active { border-color: #fff; transform: scale(1.15); }
    .m3-icon-btn {
      background: var(--m3-surf-hi); color: var(--m3-text); border: none;
      height: 26px; min-width: 26px; padding: 0 7px; border-radius: 999px; cursor: pointer;
      display: inline-flex; align-items: center; justify-content: center; font-size: 11.5px; font-weight: 700;
    }
    .m3-icon-btn:hover { background: var(--m3-surf-top); }
    .m3-search-wrap { padding: 6px 14px 8px; background: var(--m3-surf); flex-shrink: 0; }
    .m3-search {
      width: 100%; box-sizing: border-box; background: var(--m3-surf-hi); color: var(--m3-text);
      border: 1px solid transparent; border-radius: 999px; padding: 7px 14px;
      font: 12.5px "Segoe UI", Roboto, sans-serif; outline: none;
    }
    .m3-search:focus { border-color: var(--m3-p); }
    .m3-tabs {
      display: flex; flex-wrap: wrap; gap: 6px; padding: 6px 12px 10px; background: var(--m3-surf);
      border-bottom: 1px solid var(--m3-outline); flex-shrink: 0;
    }
    .m3-chip {
      position: relative; overflow: hidden; flex-shrink: 0;
      background: var(--m3-surf-hi); color: var(--m3-muted); border: 1px solid transparent;
      border-radius: 999px; padding: 5px 12px; font-size: 12px; font-weight: 600;
      cursor: pointer; white-space: nowrap;
      transition: background .2s, color .2s, transform .18s cubic-bezier(.34,1.56,.64,1);
    }
    .m3-chip:hover { color: var(--m3-text); background: var(--m3-surf-top); transform: translateY(-1px); }
    .m3-chip.active { background: var(--m3-p-cont); color: var(--m3-on-p-cont); transform: scale(1.03); }
    .m3-body { padding: 12px 14px 16px; overflow-y: auto; flex: 1; display: flex; flex-direction: column; gap: 10px; }
    .m3-body::-webkit-scrollbar { width: 6px; }
    .m3-body::-webkit-scrollbar-thumb { background: var(--m3-outline); border-radius: 6px; }
    .m3-pane { display: none; flex-direction: column; gap: 10px; }
    .m3-pane.active { display: flex; }
    @keyframes m3CardIn {
      from { opacity: 0; transform: translateY(10px) scale(0.98); }
      to { opacity: 1; transform: translateY(0) scale(1); }
    }
    .m3-pane.active .m3-card {
      animation: m3CardIn .28s cubic-bezier(.2,0,0,1) both;
    }
    .m3-pane.active .m3-card:nth-child(2) { animation-delay: 35ms; }
    .m3-pane.active .m3-card:nth-child(3) { animation-delay: 70ms; }
    .m3-pane.active .m3-card:nth-child(4) { animation-delay: 105ms; }
    .m3-card {
      background: var(--m3-surf); border-radius: 18px; padding: 11px 13px;
      border: 1px solid rgba(128,128,128,0.14);
      transition: transform .2s cubic-bezier(.2,0,0,1), box-shadow .2s, border-color .2s, background .25s;
    }
    .m3-card:hover { border-color: rgba(168,199,250,0.32); box-shadow: 0 6px 18px rgba(0,0,0,0.22); }
    .m3-card.hidden-search { display: none !important; }
    .m3-card-hdr {
      display: flex; justify-content: space-between; align-items: center;
      margin-bottom: 8px; font-size: 11.5px; font-weight: 700; color: var(--m3-muted);
      text-transform: uppercase; letter-spacing: 0.04em;
    }
    .m3-val { color: var(--m3-p); font-weight: 700; font-variant-numeric: tabular-nums; font-size: 12.5px; text-transform: none; display: inline-block; transition: color .2s; }
    .m3-val.pop { animation: m3Pop .32s cubic-bezier(.34,1.56,.64,1); }
    @keyframes m3Pop {
      0% { transform: scale(1); }
      45% { transform: scale(1.18); filter: brightness(1.3); }
      100% { transform: scale(1); }
    }
    .m3-row { display: flex; gap: 6px; flex-wrap: wrap; align-items: center; }
    .m3-btn {
      position: relative; overflow: hidden;
      background: var(--m3-surf-hi); color: var(--m3-text); border: none;
      border-radius: 999px; padding: 6px 12px; font-size: 12px; font-weight: 600;
      cursor: pointer; transition: filter .15s, transform .18s cubic-bezier(.34,1.56,.64,1), background .25s, color .25s;
    }
    .m3-btn:hover { filter: brightness(1.15); transform: translateY(-1px); }
    .m3-btn:active { transform: scale(0.94); }
    .m3-ripple {
      position: absolute; border-radius: 50%; pointer-events: none;
      background: rgba(255,255,255,0.35); transform: scale(0); opacity: 0.9;
      animation: m3Ripple .48s cubic-bezier(.2,0,0,1) forwards;
    }
    @keyframes m3Ripple {
      to { transform: scale(3.2); opacity: 0; }
    }
    .m3-icon-btn { transition: background .2s, transform .25s cubic-bezier(.34,1.56,.64,1); }
    .m3-icon-btn:hover { transform: scale(1.1); }
    .m3-icon-btn:active { transform: scale(0.9) rotate(18deg); }
    .m3-btn.filled { background: var(--m3-p); color: var(--m3-on-p); }
    .m3-btn.tonal { background: var(--m3-p-cont); color: var(--m3-on-p-cont); }
    .m3-btn.danger { background: #93000a; color: #ffdad6; }
    .m3-inp, .m3-sel {
      background: var(--m3-surf-hi); color: var(--m3-text); border: 1px solid var(--m3-outline);
      border-radius: 12px; padding: 5px 10px; font-size: 12px; outline: none;
    }
    .m3-inp:focus, .m3-sel:focus { border-color: var(--m3-p); }
    .m3-switch-row { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin-top: 8px; cursor: pointer; font-size: 12.5px; }
    .m3-sw { position: relative; width: 42px; height: 24px; flex-shrink: 0; }
    .m3-sw input { opacity: 0; width: 0; height: 0; }
    .m3-sw-track { position: absolute; inset: 0; border-radius: 999px; background: var(--m3-surf-top); border: 2px solid var(--m3-outline); transition: background .24s, border-color .24s, box-shadow .24s; }
    .m3-sw-track:before { content: ""; position: absolute; left: 3px; top: 3px; width: 14px; height: 14px; border-radius: 50%; background: var(--m3-muted); transition: transform .28s cubic-bezier(.34,1.56,.64,1), width .2s, height .2s, background .2s; }
    .m3-sw input:checked + .m3-sw-track { background: var(--m3-p); border-color: var(--m3-p); box-shadow: 0 0 10px rgba(168,199,250,0.35); }
    .m3-sw input:checked + .m3-sw-track:before { transform: translateX(18px); background: var(--m3-on-p); width: 16px; height: 16px; top: 2px; }
    .m3-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 7px; }
    .m3-stat { background: var(--m3-surf-hi); border-radius: 12px; padding: 7px 10px; transition: transform .18s; }
    .m3-stat:hover { transform: translateY(-1px); }
    .m3-stat-k { font-size: 10.5px; color: var(--m3-muted); }
    .m3-list { max-height: 250px; overflow-y: auto; display: flex; flex-direction: column; gap: 6px; margin-top: 8px; }
    .m3-item { display: flex; justify-content: space-between; align-items: center; gap: 8px; background: var(--m3-surf-hi); padding: 7px 10px; border-radius: 12px; font-size: 11.5px; transition: transform .16s, background .16s; animation: m3CardIn .2s cubic-bezier(.2,0,0,1) both; }
    .m3-item:hover { transform: translateX(2px); background: var(--m3-surf-top); }
    #dt-m3-snack {
      position: absolute; bottom: 12px; left: 14px; right: 14px; z-index: 10;
      background: var(--m3-p-cont); color: var(--m3-on-p-cont);
      padding: 9px 14px; border-radius: 14px; font-size: 12px; font-weight: 600;
      box-shadow: 0 6px 20px rgba(0,0,0,0.5); opacity: 0; pointer-events: none;
      transform: translateY(16px) scale(0.95); transition: opacity .22s, transform .28s cubic-bezier(.34,1.56,.64,1);
    }
    #dt-m3-snack.show { opacity: 1; transform: translateY(0) scale(1); }
    #dt-m3-tip {
      position: fixed; z-index: 1000000; pointer-events: none; display: none;
      max-width: 260px; background: #1e222b; color: #f1f5f9;
      border: 1px solid var(--m3-p); border-radius: 10px; padding: 6px 10px;
      font: 11.5px/1.35 "Segoe UI", Roboto, sans-serif; box-shadow: 0 8px 22px rgba(0,0,0,0.6);
      animation: m3CardIn .14s cubic-bezier(.2,0,0,1) both;
    }
  `;
  document.head.appendChild(style);

  const tipEl = document.createElement("div");
  tipEl.id = "dt-m3-tip";
  document.body.appendChild(tipEl);

  const fab = document.createElement("button");
  fab.id = "dt-m3-fab";
  document.body.appendChild(fab);

  const panel = document.createElement("div");
  panel.id = "dt-m3-panel";
  const savedCfg = loadCfg();
  if (savedCfg.left && savedCfg.top) {
    panel.style.left = savedCfg.left; panel.style.top = savedCfg.top; panel.style.right = "auto";
  }

  const sw = (id, i18nKey) => `
    <label class="m3-switch-row">
      <span data-i18n="${i18nKey}"></span>
      <span class="m3-sw"><input type="checkbox" id="${id}"><span class="m3-sw-track"></span></span>
    </label>`;

  panel.innerHTML = `
    <div class="m3-top" id="dt-drag">
      <div class="m3-title">Devices Tycoon · MegaMod v5</div>
      <div class="m3-top-actions">
        <span class="m3-dot" data-theme="blue" style="background:#3b82f6"></span>
        <span class="m3-dot" data-theme="violet" style="background:#8b5cf6"></span>
        <span class="m3-dot" data-theme="emerald" style="background:#10b981"></span>
        <span class="m3-dot" data-theme="amber" style="background:#f59e0b"></span>
        <span class="m3-dot" data-theme="rose" style="background:#f43f5e"></span>
        <button class="m3-icon-btn" id="m3-lang" data-tip="Switch language: RU / EN">RU</button>
        <button class="m3-icon-btn" id="m3-mode" data-tip="Dark / Light">🌙</button>
        <button class="m3-icon-btn" id="m3-close">✕</button>
      </div>
    </div>
    <div class="m3-search-wrap">
      <input class="m3-search" id="m3-global-search">
    </div>
    <div class="m3-tabs">
      <button class="m3-chip active" data-tab="res" data-i18n="tabs.res"></button>
      <button class="m3-chip" data-tab="dev" data-i18n="tabs.dev"></button>
      <button class="m3-chip" data-tab="mydev" data-i18n="tabs.mydev"></button>
      <button class="m3-chip" data-tab="tech" data-i18n="tabs.tech"></button>
      <button class="m3-chip" data-tab="market" data-i18n="tabs.market"></button>
      <button class="m3-chip" data-tab="social" data-i18n="tabs.social"></button>
      <button class="m3-chip" data-tab="world" data-i18n="tabs.world"></button>
      <button class="m3-chip" data-tab="vars" data-i18n="tabs.vars"></button>
    </div>
    <div class="m3-body">
      <div class="m3-pane active" data-pane="res">
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrPresets"></span><span class="m3-val" data-i18n="autosave"></span></div>
          <div class="m3-row">
            <button class="m3-btn filled" id="p-god" data-i18n="pGod"></button>
            <button class="m3-btn tonal" id="p-easy" data-i18n="pEasy"></button>
            <button class="m3-btn" id="p-reset" data-i18n="pReset"></button>
          </div>
        </div>
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrBudget"></span><span class="m3-val" id="v-budget">—</span></div>
          <div class="m3-row">
            <button class="m3-btn tonal" data-add="Budget:1000000">+1M</button>
            <button class="m3-btn tonal" data-add="Budget:100000000">+100M</button>
            <button class="m3-btn tonal" data-add="Budget:1000000000">+1B</button>
            <input class="m3-inp" id="i-budget" type="number" style="width:105px" data-i18n-ph="sumPh">
            <button class="m3-btn" id="s-budget" data-i18n="set"></button>
          </div>
          ${sw("c-freeze-budget", "swFreezeBudget")}
        </div>
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrRes"></span><span class="m3-val" id="v-res">—</span></div>
          <div class="m3-row">
            <button class="m3-btn tonal" data-add="ResearchCoins:10000">+10K</button>
            <button class="m3-btn tonal" data-add="ResearchCoins:100000">+100K</button>
            <button class="m3-btn tonal" data-add="ResearchCoins:1000000">+1M</button>
          </div>
          ${sw("c-freeze-res", "swFreezeRes")}
        </div>
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrFans"></span><span class="m3-val" id="v-fans">—</span></div>
          <div class="m3-row">
            <button class="m3-btn tonal" data-add="Fans:100000">+100K</button>
            <button class="m3-btn tonal" data-add="Fans:1000000">+1M</button>
            <button class="m3-btn tonal" data-add="Fans:10000000">+10M</button>
            <button class="m3-btn" id="b-clear-loan" data-i18n="loanZero"></button>
          </div>
          ${sw("c-zero-exp", "swZeroExp")}
        </div>
      </div>

      <div class="m3-pane" data-pane="dev">
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrDev"></span><span class="m3-val" id="v-stars">—</span></div>
          <div class="m3-row">
            <button class="m3-btn filled" id="b-instant-dev" data-i18n="finishNow"></button>
            <button class="m3-btn tonal" id="b-ten-stars" data-i18n="tenNow"></button>
          </div>
          ${sw("c-auto-dev", "swAutoDev")}
          ${sw("c-force-stars", "swForceStars")}
        </div>
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrLimits"></span><span class="m3-val" data-i18n="unlock"></span></div>
          <div class="m3-row">
            <button class="m3-btn tonal" id="b-unlock-editor" data-i18n="unlockEditor"></button>
          </div>
          ${sw("c-unlock-year", "swUnlockYear")}
          ${sw("c-zero-cost", "swZeroCost")}
        </div>
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrBubbles"></span></div>
          <div class="m3-row" style="margin-bottom:5px"><span style="width:102px"><span data-i18n="bDes"></span>: <b id="v-bdes">—</b></span><button class="m3-btn" data-sub="BubblesDesign:50">-50</button><button class="m3-btn" data-sub="BubblesDesign:500">-500</button><button class="m3-btn tonal" data-set="BubblesDesign:0">= 0</button></div>
          <div class="m3-row" style="margin-bottom:5px"><span style="width:102px"><span data-i18n="bTech"></span>: <b id="v-btech">—</b></span><button class="m3-btn" data-sub="BubblesTechnology:50">-50</button><button class="m3-btn" data-sub="BubblesTechnology:500">-500</button><button class="m3-btn tonal" data-set="BubblesTechnology:0">= 0</button></div>
          <div class="m3-row" style="margin-bottom:5px"><span style="width:102px"><span data-i18n="bBugs"></span>: <b id="v-bbugs">—</b></span><button class="m3-btn" data-sub="BubblesBugs:50">-50</button><button class="m3-btn" data-sub="BubblesBugs:500">-500</button><button class="m3-btn tonal" data-set="BubblesBugs:0">= 0</button></div>
          <div class="m3-row"><span style="width:102px"><span data-i18n="bEng"></span>: <b id="v-beng">—</b></span><button class="m3-btn" data-sub="BubblesEngineers:50">-50</button><button class="m3-btn" data-sub="BubblesEngineers:500">-500</button><button class="m3-btn tonal" data-set="BubblesEngineers:0">= 0</button></div>
        </div>
      </div>

      <div class="m3-pane" data-pane="mydev">
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrMyDev"></span><span class="m3-val" id="v-dev-cnt">—</span></div>
          <div class="m3-row" style="margin-bottom:6px">
            <select class="m3-sel" id="sel-dev-cat"></select>
            <button class="m3-btn" id="b-ref-devs" data-i18n="refresh"></button>
            <button class="m3-btn filled" id="b-bestseller" data-i18n="allHits"></button>
          </div>
          <div class="m3-list" id="m3-dev-list"></div>
        </div>
      </div>

      <div class="m3-pane" data-pane="tech">
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrAllTech"></span><span class="m3-val" id="v-tech-cnt">—</span></div>
          <div class="m3-row">
            <button class="m3-btn filled" id="b-unlock-all-tech" data-i18n="unlockAllTech"></button>
            <button class="m3-btn tonal" id="b-free-tech" data-i18n="freeTech"></button>
            <button class="m3-btn" id="b-refresh-tech" data-i18n="refresh"></button>
          </div>
        </div>
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrPickTech"></span><span class="m3-val" style="font-size:10.5px" data-i18n="namesHint"></span></div>
          <input class="m3-inp" id="i-tech-filter" style="width:100%;box-sizing:border-box" data-i18n-ph="techFilterPh">
          <div class="m3-list" id="dt-tech-list"></div>
        </div>
      </div>

      <div class="m3-pane" data-pane="market">
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrShopStock"></span><span class="m3-val" id="v-shops">—</span></div>
          <div class="m3-row" style="margin-bottom:6px">
            <button class="m3-btn tonal" data-add="MyShopsTotalEarnings:10000000" data-i18n="m10shop"></button>
            <button class="m3-btn tonal" data-add="MyShopsTotal:50" data-i18n="p50shop"></button>
            <button class="m3-btn" id="b-max-shop-specs" data-i18n="upg100"></button>
          </div>
          <div class="m3-row">
            <button class="m3-btn tonal" data-set="InvestingStock_TotalPrice:0" data-i18n="stock0"></button>
            <button class="m3-btn tonal" data-add="InvestingStock_Count:1000" data-i18n="p1000stock"></button>
            <button class="m3-btn" data-add="ResearchInvest_AvarageEarnings:10000000" data-i18n="m10rd"></button>
          </div>
          ${sw("c-free-shops", "swFreeShops")}
        </div>
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrComp"></span><span class="m3-val" id="v-comp-cnt">—</span></div>
          <div class="m3-row">
            <button class="m3-btn danger" id="b-nerf-comp" data-i18n="nerfComp"></button>
            <button class="m3-btn" id="b-crush-comp" data-i18n="crushComp"></button>
            <button class="m3-btn" id="b-ref-comp" data-i18n="top20"></button>
          </div>
          <div class="m3-list" id="m3-comp-list"></div>
        </div>
      </div>

      <div class="m3-pane" data-pane="social">
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrSocial"></span></div>
          <div class="m3-row" style="margin-bottom:6px">
            <button class="m3-btn filled" id="b-viral-social" data-i18n="viralSocial"></button>
            <button class="m3-btn tonal" data-set="MyOSRating:100" data-i18n="os100"></button>
          </div>
          <div class="m3-row">
            <button class="m3-btn tonal" data-set="Presentation_Popularity:100" data-i18n="pres100"></button>
            <button class="m3-btn tonal" data-add="Presentation_NewFans:1000000" data-i18n="presFans"></button>
            <button class="m3-btn" data-set="AwardSpeed:10" data-i18n="award10"></button>
          </div>
        </div>
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrMkt"></span></div>
          <div class="m3-row">
            <button class="m3-btn tonal" data-set="Marketing_AvarageHype:100" data-i18n="hype100"></button>
            <button class="m3-btn tonal" data-add="Marketing_Audience:1000000" data-i18n="aud1m"></button>
          </div>
          ${sw("c-free-mkt", "swFreeMkt")}
        </div>
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrStats"></span></div>
          <div class="m3-grid">
            <div class="m3-stat"><div class="m3-stat-k" data-i18n="stDate"></div><div class="m3-val" id="s-date">—</div></div>
            <div class="m3-stat"><div class="m3-stat-k" data-i18n="stShops"></div><div class="m3-val" id="s-shops">—</div></div>
            <div class="m3-stat"><div class="m3-stat-k" data-i18n="stShopEarn"></div><div class="m3-val" id="s-shop-earn">—</div></div>
            <div class="m3-stat"><div class="m3-stat-k" data-i18n="stOsPres"></div><div class="m3-val" id="s-os-pres">—</div></div>
            <div class="m3-stat"><div class="m3-stat-k" data-i18n="stExp"></div><div class="m3-val" id="s-exp">—</div></div>
            <div class="m3-stat"><div class="m3-stat-k" data-i18n="stLoan"></div><div class="m3-val" id="s-loan">—</div></div>
          </div>
        </div>
      </div>

      <div class="m3-pane" data-pane="world">
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrOffice"></span><span class="m3-val" id="v-perks">—</span></div>
          <div class="m3-row" style="margin-bottom:6px">
            <button class="m3-btn filled" id="b-all-perks" data-i18n="allPerks"></button>
            <button class="m3-btn tonal" id="b-max-skills" data-i18n="maxSkills"></button>
            <button class="m3-btn tonal" id="b-add-staff" data-i18n="addStaff"></button>
          </div>
          <div class="m3-row">
            <button class="m3-btn" data-add="OfficeEmployeesMax:10" data-i18n="p10slots"></button>
            <button class="m3-btn" data-set="OfficeLevelOpened:5" data-i18n="allOffices"></button>
            <button class="m3-btn" id="b-max-office" data-i18n="depts10"></button>
          </div>
        </div>
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrSpeed"></span><span class="m3-val" id="v-speed">x1</span></div>
          <div class="m3-row" style="margin-bottom:8px">
            <button class="m3-btn dt-spd filled" data-spd="1">x1</button>
            <button class="m3-btn dt-spd" data-spd="2">x2</button>
            <button class="m3-btn dt-spd" data-spd="5">x5</button>
            <button class="m3-btn dt-spd" data-spd="10">x10</button>
            <button class="m3-btn dt-spd" data-spd="20">x20</button>
          </div>
          <div class="m3-row">
            <button class="m3-btn tonal" data-add="Month:1" data-i18n="p1m"></button>
            <button class="m3-btn tonal" data-add="Year:1" data-i18n="p1y"></button>
            <button class="m3-btn" data-add="Year:-1" data-i18n="m1y"></button>
          </div>
        </div>
      </div>

      <div class="m3-pane" data-pane="vars">
        <div class="m3-card">
          <div class="m3-card-hdr"><span data-i18n="hdrVars"></span></div>
          <input class="m3-inp" id="i-vsearch" style="width:100%;box-sizing:border-box;margin-bottom:6px" data-i18n-ph="vSearchPh">
          <div class="m3-row">
            <input class="m3-inp" id="i-vname" style="width:185px" data-i18n-ph="vNamePh">
            <input class="m3-inp" id="i-vval" style="width:105px" data-i18n-ph="vValPh">
            <button class="m3-btn filled" id="b-vset">OK</button>
          </div>
          <div class="m3-list" id="dt-var-list"></div>
        </div>
      </div>
    </div>
    <div id="dt-m3-snack"></div>
  `;
  document.body.appendChild(panel);

  const DEV_ARRAYS = [
    "ArraySmartphones","ArrayTablets","ArrayLaptops","ArrayWatches","ArrayHeadphones",
    "ArrayTV","ArrayScooters","ArrayKeyboards","ArrayConsoles","ArrayVRConsoles",
    "ArrayMyCPU_SmartphonesEarnings","ArrayMyCPU_LaptopsEarnings","ArrayMyGPU_LaptopsEarnings"
  ];

  const resolveKey = (obj, path) => path.split(".").reduce((o, k) => (o ? o[k] : undefined), obj);
  const applyLang = (lang) => {
    curLang = lang === "en" ? "en" : "ru";
    saveCfg({ lang: curLang });
    const d = T();
    fab.textContent = d.fab;
    fab.dataset.tip = d.fabTip;
    document.getElementById("m3-lang").textContent = curLang.toUpperCase();
    document.getElementById("m3-global-search").placeholder = d.searchPh;
    panel.querySelectorAll("[data-i18n]").forEach((el) => {
      const val = resolveKey(d, el.dataset.i18n);
      if (val !== undefined) el.textContent = val;
    });
    panel.querySelectorAll("[data-i18n-ph]").forEach((el) => {
      const val = resolveKey(d, el.dataset.i18nPh);
      if (val !== undefined) el.placeholder = val;
    });
    const sel = document.getElementById("sel-dev-cat");
    const prev = sel.value || DEV_ARRAYS[0];
    sel.innerHTML = DEV_ARRAYS.map((a, idx) => `<option value="${a}">${d.cats[idx] || a}</option>`).join("");
    sel.value = prev;
  };
  applyLang(curLang);

  let snackT = null;
  const toast = (msg) => {
    const el = document.getElementById("dt-m3-snack");
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(snackT);
    snackT = setTimeout(() => el.classList.remove("show"), 2200);
  };

  document.getElementById("m3-lang").addEventListener("click", () => {
    applyLang(curLang === "ru" ? "en" : "ru");
    toast(T().tLang);
  });

  const applyTheme = (key) => {
    const th = THEMES[key] || THEMES.blue;
    const root = document.documentElement.style;
    root.setProperty("--m3-p", th.p); root.setProperty("--m3-on-p", th.onP);
    root.setProperty("--m3-p-cont", th.pCont); root.setProperty("--m3-on-p-cont", th.onPCont);
    panel.querySelectorAll(".m3-dot").forEach((d) => d.classList.toggle("active", d.dataset.theme === key));
    saveCfg({ theme: key });
  };
  applyTheme(savedCfg.theme || "blue");
  if (savedCfg.lightMode) { panel.classList.add("light"); document.getElementById("m3-mode").textContent = "☀️"; }

  panel.querySelectorAll(".m3-dot").forEach((d) => d.addEventListener("click", () => applyTheme(d.dataset.theme)));
  document.getElementById("m3-mode").addEventListener("click", (e) => {
    const isLight = panel.classList.toggle("light");
    e.target.textContent = isLight ? "☀️" : "🌙";
    saveCfg({ lightMode: isLight });
  });

  document.getElementById("m3-global-search").addEventListener("input", (e) => {
    const q = e.target.value.trim().toLowerCase();
    const panes = panel.querySelectorAll(".m3-pane");
    const cards = panel.querySelectorAll(".m3-card");
    if (!q) {
      cards.forEach((c) => c.classList.remove("hidden-search"));
      const actTab = panel.querySelector(".m3-chip.active")?.dataset.tab || "res";
      panes.forEach((p) => p.classList.toggle("active", p.dataset.pane === actTab));
      return;
    }
    panes.forEach((p) => p.classList.add("active"));
    cards.forEach((c) => c.classList.toggle("hidden-search", !c.textContent.toLowerCase().includes(q)));
  });

  const syncControls = () => {
    document.getElementById("c-freeze-budget").checked = freezeBudgetVal !== null;
    document.getElementById("c-freeze-res").checked = freezeResearchVal !== null;
    document.getElementById("c-zero-exp").checked = zeroExpenses;
    document.getElementById("c-auto-dev").checked = autoInstantDev;
    document.getElementById("c-force-stars").checked = forceTenStars;
    document.getElementById("c-unlock-year").checked = unlockAllYear;
    document.getElementById("c-zero-cost").checked = zeroDeviceCost;
    document.getElementById("c-free-shops").checked = freeShops;
    document.getElementById("c-free-mkt").checked = freeMarketing;
    const spd = rt ? Number(rt.timeScale) || 1 : 1;
    document.getElementById("v-speed").textContent = "x" + spd;
    panel.querySelectorAll(".dt-spd").forEach((b) => b.classList.toggle("filled", Number(b.dataset.spd) === spd));
  };

  document.addEventListener("mousemove", (e) => {
    const target = e.target && e.target.closest ? e.target.closest("[data-tip]") : null;
    if (target && (panel.contains(target) || target === fab)) {
      tipEl.textContent = target.dataset.tip;
      tipEl.style.display = "block";
      tipEl.style.left = Math.min(window.innerWidth - 275, e.clientX + 12) + "px";
      tipEl.style.top = Math.min(window.innerHeight - 60, e.clientY + 14) + "px";
    } else {
      tipEl.style.display = "none";
    }
  });

  const getArr = (name) => {
    try { return rt && rt.objects && rt.objects[name] ? rt.objects[name].getFirstInstance() : null; }
    catch (e) { return null; }
  };

  const resNames = new Map();
  const cacheResearchNames = () => {
    const tmp = getArr("ArrayResearchPage_Temp");
    if (!tmp) return;
    for (let i = 0; i < tmp.width; i++) {
      const id = Number(tmp.getAt(i, 0));
      const title = String(tmp.getAt(i, 1) || "").replace(/\[[^\]]+\]/g, "").trim();
      if (Number.isFinite(id) && title) resNames.set(id, title);
    }
  };

  // Material 3 Ripple effect on buttons, chips and FAB
  const spawnRipple = (e) => {
    const btn = e.target && e.target.closest ? e.target.closest(".m3-btn, .m3-chip, #dt-m3-fab") : null;
    if (!btn) return;
    const rect = btn.getBoundingClientRect();
    const size = Math.max(rect.width, rect.height);
    const rip = document.createElement("span");
    rip.className = "m3-ripple";
    rip.style.width = rip.style.height = size + "px";
    rip.style.left = (e.clientX - rect.left - size / 2) + "px";
    rip.style.top = (e.clientY - rect.top - size / 2) + "px";
    btn.appendChild(rip);
    setTimeout(() => rip.remove(), 500);
  };
  panel.addEventListener("pointerdown", spawnRipple);
  fab.addEventListener("pointerdown", spawnRipple);

  const setValAnim = (id, text) => {
    const el = document.getElementById(id);
    if (!el) return;
    if (el.textContent !== text) {
      el.textContent = text;
      el.classList.remove("pop");
      void el.offsetWidth;
      el.classList.add("pop");
    }
  };

  const fmt = (n) => typeof n === "number" ? n.toLocaleString(curLang === "ru" ? "ru-RU" : "en-US") : String(n ?? "—");
  const updateDisplay = () => {
    if (!rt || !rt.globalVars) return;
    const gv = rt.globalVars;
    setValAnim("v-budget", fmt(gv.Budget));
    setValAnim("v-res", fmt(gv.ResearchCoins));
    setValAnim("v-fans", fmt(gv.Fans));
    document.getElementById("v-bdes").textContent = fmt(gv.BubblesDesign);
    document.getElementById("v-btech").textContent = fmt(gv.BubblesTechnology);
    document.getElementById("v-bbugs").textContent = fmt(gv.BubblesBugs);
    document.getElementById("v-beng").textContent = fmt(gv.BubblesEngineers);
    setValAnim("v-stars", `${gv.ReviewRating_1}/${gv.ReviewRating_2}/${gv.ReviewRating_3}/${gv.ReviewRating_4}`);
    document.getElementById("v-shops").textContent = fmt(gv.MyShopsTotal);
    document.getElementById("s-date").textContent = `${gv.Day}.${gv.Month}.${gv.Year}`;
    document.getElementById("s-shops").textContent = `${fmt(gv.MyShopsTotal)} / ${fmt(gv.MyShopsCountries)}`;
    document.getElementById("s-shop-earn").textContent = fmt(gv.MyShopsTotalEarnings);
    document.getElementById("s-os-pres").textContent = `${fmt(gv.MyOSRating)} / ${fmt(gv.Presentation_Popularity)}`;
    document.getElementById("s-exp").textContent = `${fmt(gv.TaxesExpences)} / ${fmt(gv.SalaryExpences)}`;
    document.getElementById("s-loan").textContent = fmt(gv.Bank_TotalLoan);
  };

  const renderMyDevices = () => {
    const arrName = document.getElementById("sel-dev-cat").value;
    const list = document.getElementById("m3-dev-list");
    const arr = getArr(arrName);
    if (!arr) { list.innerHTML = `<div class="m3-item">${T().noGame}</div>`; return; }
    list.innerHTML = "";
    let cnt = 0;
    for (let i = 0; i < arr.width; i++) {
      if (Number(arr.getAt(i, 0)) <= 0) continue;
      cnt++;
      const name = String(arr.getAt(i, 8) || `#${i + 1}`);
      const sold = Number(arr.getAt(i, 1)) || 0, rat = Number(arr.getAt(i, 5)) || 0, hype = Number(arr.getAt(i, 6)) || 0;
      const row = document.createElement("div");
      row.className = "m3-item";
      row.innerHTML = `
        <div><b>${name}</b><div style="font-size:10.5px;color:var(--m3-muted)">${T().soldLbl}: ${fmt(sold)} · ★${rat} · Hype: ${hype}</div></div>
        <div style="display:flex;gap:4px">
          <button class="m3-btn tonal" data-di="${i}" data-da="sold">+1M</button>
          <button class="m3-btn filled" data-di="${i}" data-da="max">10★</button>
        </div>`;
      list.appendChild(row);
    }
    document.getElementById("v-dev-cnt").textContent = String(cnt);
    if (!cnt) list.innerHTML = `<div class="m3-item">${T().noDevs}</div>`;
    list.querySelectorAll("button[data-di]").forEach((b) => b.addEventListener("click", () => {
      const i = Number(b.dataset.di);
      if (b.dataset.da === "sold") arr.setAt((Number(arr.getAt(i, 1)) || 0) + 1000000, i, 1);
      else { arr.setAt(100, i, 2); arr.setAt(10, i, 5); arr.setAt(100, i, 6); }
      renderMyDevices(); toast("✓ OK");
    }));
  };
  document.getElementById("sel-dev-cat").addEventListener("change", renderMyDevices);
  document.getElementById("b-ref-devs").addEventListener("click", renderMyDevices);

  document.getElementById("b-bestseller").addEventListener("click", () => {
    let boosted = 0;
    for (const name of DEV_ARRAYS) {
      const arr = getArr(name);
      if (!arr) continue;
      for (let i = 0; i < arr.width; i++) {
        if (Number(arr.getAt(i, 0)) > 0) {
          arr.setAt((Number(arr.getAt(i, 1)) || 0) + 1000000, i, 1);
          arr.setAt(100, i, 2); arr.setAt(10, i, 5); arr.setAt(100, i, 6);
          boosted++;
        }
      }
    }
    renderMyDevices(); toast(`✓ +${boosted}`);
  });

  const getCompanyName = (cid) => {
    const cn = getArr("ArrayCompanyNames");
    return cn ? String(cn.getAt(cid, 1) || cn.getAt(cid, 0) || `#${cid}`) : `#${cid}`;
  };
  const renderCompetitors = () => {
    const arr = getArr("ArrayRatingsCompanies"), list = document.getElementById("m3-comp-list");
    if (!arr) { list.innerHTML = `<div class="m3-item">${T().noGame}</div>`; return; }
    const items = [];
    for (let i = 0; i < arr.width; i++) {
      const cid = Number(arr.getAt(i, 0)), score = Number(arr.getAt(i, 4)) || 0;
      if (score > 0) items.push({ name: getCompanyName(cid), score });
    }
    items.sort((a, b) => b.score - a.score);
    document.getElementById("v-comp-cnt").textContent = String(items.length);
    list.innerHTML = "";
    for (const c of items.slice(0, 20)) {
      const row = document.createElement("div");
      row.className = "m3-item";
      row.innerHTML = `<span><b>${c.name}</b></span><span class="m3-val">${c.score.toFixed(1)}</span>`;
      list.appendChild(row);
    }
  };
  document.getElementById("b-ref-comp").addEventListener("click", renderCompetitors);
  document.getElementById("b-nerf-comp").addEventListener("click", () => {
    const arr = getArr("ArrayRatingsCompanies");
    if (!arr) return;
    for (let i = 0; i < arr.width; i++) for (const col of [4, 6, 7]) { const v = Number(arr.getAt(i, col)) || 0; if (v > 1) arr.setAt(Math.max(1, v / 10), i, col); }
    renderCompetitors(); toast("✓ ÷10");
  });
  document.getElementById("b-crush-comp").addEventListener("click", () => {
    const arr = getArr("ArrayRatingsCompanies");
    if (!arr) return;
    for (let i = 0; i < arr.width; i++) if (Number(arr.getAt(i, 4)) > 0) { arr.setAt(1, i, 4); arr.setAt(1, i, 6); arr.setAt(1, i, 7); }
    renderCompetitors(); toast("✓ = 1");
  });

  document.getElementById("b-viral-social").addEventListener("click", () => {
    const posts = getArr("ArraySocialMedia_Posts");
    if (posts) for (let i = 0; i < posts.width; i++) for (let c = 4; c <= 8; c++) { const v = posts.getAt(i, c); if (typeof v === "number" && v > 0) posts.setAt(v + 100000, i, c); }
    if (rt && rt.globalVars) rt.globalVars.Fans += 500000;
    toast("✓ +500K Fans & Viral Boost");
  });

  document.getElementById("b-unlock-editor").addEventListener("click", () => {
    if (!rt || !rt.globalVars) return;
    for (const k of Object.keys(rt.globalVars)) if (k.endsWith("Opened") && typeof rt.globalVars[k] === "number") rt.globalVars[k] = Math.max(rt.globalVars[k], 50);
    toast("✓ Editor Unlocked");
  });

  const unlockAllTech = () => {
    const arrRes = getArr("ArrayResearch"), arrMy = getArr("ArrayMyResearch");
    if (!arrRes || !arrMy) return 0;
    let c = 0;
    for (let id = 0; id < 800; id++) { const m = Number(arrRes.getAt(id, 0)) || 0; if (m > 0) { arrMy.setAt(m, id, 0); c++; } }
    return c;
  };
  const unlockAllPerks = () => {
    const arr = getArr("ArrayMyPerks");
    if (!arr) return 0;
    for (let i = 0; i < arr.width; i++) { arr.setAt(1, i, 0); arr.setAt(1, i, 1); }
    return arr.width;
  };
  const renderTechList = () => {
    cacheResearchNames();
    const list = document.getElementById("dt-tech-list"), cntEl = document.getElementById("v-tech-cnt");
    const arrRes = getArr("ArrayResearch"), arrMy = getArr("ArrayMyResearch");
    if (!arrRes || !arrMy) { list.innerHTML = `<div class="m3-item">${T().noGame}</div>`; return; }
    const q = document.getElementById("i-tech-filter").value.trim().toLowerCase();
    list.innerHTML = "";
    let total = 0, maxed = 0, shown = 0;
    for (let id = 0; id < 800; id++) {
      const maxLvl = Number(arrRes.getAt(id, 0)) || 0;
      if (maxLvl <= 0) continue;
      total++;
      const curLvl = Number(arrMy.getAt(id, 0)) || 0;
      if (curLvl >= maxLvl) maxed++;
      const title = resNames.get(id) || `#${id}`;
      if ((q === "не" || q === "no") && curLvl >= maxLvl) continue;
      if (q && q !== "не" && q !== "no" && !title.toLowerCase().includes(q) && !String(id).includes(q)) continue;
      if (shown >= 80) continue;
      shown++;
      const row = document.createElement("div");
      row.className = "m3-item";
      row.innerHTML = `
        <div><b>${title}</b> <span style="color:var(--m3-muted)">(#${id})</span><div style="font-size:10.5px;color:var(--m3-p)">${T().lvl}: ${curLvl}/${maxLvl}</div></div>
        <div style="display:flex;gap:4px">
          <button class="m3-btn" data-tid="${id}" data-act="up">+1</button>
          <button class="m3-btn tonal" data-tid="${id}" data-act="max">${T().maxBtn}</button>
        </div>`;
      list.appendChild(row);
    }
    cntEl.textContent = `${maxed}/${total}`;
    list.querySelectorAll("button[data-tid]").forEach((b) => b.addEventListener("click", () => {
      const id = Number(b.dataset.tid), maxLvl = Number(arrRes.getAt(id, 0)) || 1, curLvl = Number(arrMy.getAt(id, 0)) || 0;
      arrMy.setAt(b.dataset.act === "max" ? maxLvl : Math.min(maxLvl, curLvl + 1), id, 0);
      renderTechList();
    }));
  };
  document.getElementById("b-unlock-all-tech").addEventListener("click", () => { const c = unlockAllTech(); renderTechList(); toast(`✓ ${c}`); });
  document.getElementById("b-free-tech").addEventListener("click", () => {
    const arrRes = getArr("ArrayResearch");
    if (!arrRes) return;
    for (let id = 0; id < 800; id++) if ((Number(arrRes.getAt(id, 0)) || 0) > 0) { arrRes.setAt(0, id, 1); arrRes.setAt(0, id, 2); }
    toast("✓ $0");
  });
  document.getElementById("b-refresh-tech").addEventListener("click", renderTechList);
  document.getElementById("i-tech-filter").addEventListener("input", renderTechList);

  document.getElementById("p-god").addEventListener("click", () => {
    if (!rt) return;
    const gv = rt.globalVars;
    gv.Budget = 100000000000; gv.ResearchCoins = 10000000; gv.Fans = 50000000;
    freezeBudgetVal = gv.Budget; freezeResearchVal = gv.ResearchCoins;
    autoInstantDev = true; forceTenStars = true; globalThis.__dtForceTenStars = true;
    unlockAllYear = true; globalThis.__dtUnlockAllYear = true; zeroExpenses = true;
    unlockAllTech(); unlockAllPerks();
    saveCfg({ freezeBudget: true, freezeBudgetVal, freezeResearch: true, freezeResearchVal, autoInstantDev: true, forceTenStars: true, unlockAllYear: true, zeroExpenses: true });
    syncControls(); updateDisplay(); toast(T().tGod);
  });
  document.getElementById("p-easy").addEventListener("click", () => {
    if (!rt) return;
    const gv = rt.globalVars;
    gv.Budget = Math.max(gv.Budget, 10000000); gv.ResearchCoins = Math.max(gv.ResearchCoins, 50000);
    gv.Fans = Math.max(gv.Fans, 100000); gv.BubblesBugs = 0;
    updateDisplay(); toast(T().tEasy);
  });
  document.getElementById("p-reset").addEventListener("click", () => {
    freezeBudgetVal = null; freezeResearchVal = null;
    autoInstantDev = false; forceTenStars = false; globalThis.__dtForceTenStars = false;
    unlockAllYear = false; globalThis.__dtUnlockAllYear = false; zeroDeviceCost = false;
    freeShops = false; freeMarketing = false; zeroExpenses = false;
    saveCfg({ freezeBudget: false, freezeResearch: false, autoInstantDev: false, forceTenStars: false, unlockAllYear: false, zeroDeviceCost: false, freeShops: false, freeMarketing: false, zeroExpenses: false });
    syncControls(); toast(T().tReset);
  });

  panel.querySelectorAll(".m3-chip").forEach((tab) => tab.addEventListener("click", () => {
    document.getElementById("m3-global-search").value = "";
    panel.querySelectorAll(".m3-card").forEach((c) => c.classList.remove("hidden-search"));
    panel.querySelectorAll(".m3-chip").forEach((t) => t.classList.remove("active"));
    panel.querySelectorAll(".m3-pane").forEach((p) => p.classList.remove("active"));
    tab.classList.add("active");
    panel.querySelector(`.m3-pane[data-pane="${tab.dataset.tab}"]`).classList.add("active");
    if (tab.dataset.tab === "vars") renderVarList();
    if (tab.dataset.tab === "tech") renderTechList();
    if (tab.dataset.tab === "mydev") renderMyDevices();
    if (tab.dataset.tab === "market") renderCompetitors();
  }));

  const toggle = () => { panel.classList.toggle("open"); updateDisplay(); };
  fab.addEventListener("click", toggle);
  document.getElementById("m3-close").addEventListener("click", toggle);
  window.addEventListener("keydown", (e) => { if (e.key === "F2" || e.key === "Insert") { e.preventDefault(); toggle(); } });
  panel.addEventListener("keydown", (e) => e.stopPropagation());
  panel.addEventListener("keyup", (e) => e.stopPropagation());
  panel.addEventListener("mousedown", (e) => e.stopPropagation());

  panel.querySelectorAll("[data-add]").forEach((btn) => btn.addEventListener("click", () => {
    if (!rt) return;
    const [k, v] = btn.dataset.add.split(":");
    rt.globalVars[k] = (Number(rt.globalVars[k]) || 0) + Number(v);
    updateDisplay(); toast(`✓ ${k}`);
  }));
  panel.querySelectorAll("[data-sub]").forEach((btn) => btn.addEventListener("click", () => {
    if (!rt) return;
    const [k, v] = btn.dataset.sub.split(":");
    rt.globalVars[k] = Math.max(0, (Number(rt.globalVars[k]) || 0) - Number(v));
    updateDisplay();
  }));
  panel.querySelectorAll("[data-set]").forEach((btn) => btn.addEventListener("click", () => {
    if (!rt) return;
    const [k, v] = btn.dataset.set.split(":");
    rt.globalVars[k] = Number(v);
    updateDisplay(); toast(`✓ ${k} = ${v}`);
  }));

  document.getElementById("s-budget").addEventListener("click", () => {
    if (!rt) return;
    const val = Number(document.getElementById("i-budget").value);
    if (!Number.isNaN(val)) {
      rt.globalVars.Budget = val;
      if (freezeBudgetVal !== null) { freezeBudgetVal = val; saveCfg({ freezeBudgetVal: val }); }
      updateDisplay(); toast(`✓ ${fmt(val)}`);
    }
  });

  document.getElementById("c-freeze-budget").addEventListener("change", (e) => { freezeBudgetVal = e.target.checked && rt ? rt.globalVars.Budget : null; saveCfg({ freezeBudget: e.target.checked, freezeBudgetVal }); });
  document.getElementById("c-freeze-res").addEventListener("change", (e) => { freezeResearchVal = e.target.checked && rt ? rt.globalVars.ResearchCoins : null; saveCfg({ freezeResearch: e.target.checked, freezeResearchVal }); });
  document.getElementById("c-zero-exp").addEventListener("change", (e) => { zeroExpenses = e.target.checked; saveCfg({ zeroExpenses }); });
  document.getElementById("c-auto-dev").addEventListener("change", (e) => { autoInstantDev = e.target.checked; saveCfg({ autoInstantDev }); });
  document.getElementById("c-force-stars").addEventListener("change", (e) => { forceTenStars = e.target.checked; globalThis.__dtForceTenStars = e.target.checked; saveCfg({ forceTenStars }); });
  document.getElementById("c-unlock-year").addEventListener("change", (e) => { unlockAllYear = e.target.checked; globalThis.__dtUnlockAllYear = e.target.checked; saveCfg({ unlockAllYear }); toast(e.target.checked ? T().tYearOn : T().tYearOff); });
  document.getElementById("c-zero-cost").addEventListener("change", (e) => { zeroDeviceCost = e.target.checked; saveCfg({ zeroDeviceCost }); });
  document.getElementById("c-free-shops").addEventListener("change", (e) => { freeShops = e.target.checked; saveCfg({ freeShops }); });
  document.getElementById("c-free-mkt").addEventListener("change", (e) => { freeMarketing = e.target.checked; saveCfg({ freeMarketing }); });

  document.getElementById("b-instant-dev").addEventListener("click", () => {
    if (!rt) return;
    rt.globalVars.BubblesDesign = 0; rt.globalVars.BubblesTechnology = 0;
    rt.globalVars.BubblesBugs = 0; rt.globalVars.BubblesEngineers = 0;
    updateDisplay(); toast(T().tDevDone);
  });
  document.getElementById("b-ten-stars").addEventListener("click", () => {
    if (!rt) return;
    rt.globalVars.ReviewRating_1 = 10; rt.globalVars.ReviewRating_2 = 10;
    rt.globalVars.ReviewRating_3 = 10; rt.globalVars.ReviewRating_4 = 10;
    updateDisplay(); toast(T().tTen);
  });
  document.getElementById("b-clear-loan").addEventListener("click", () => {
    if (!rt) return;
    rt.globalVars.Bank_TotalLoan = 0; rt.globalVars.Bank_PayLoan = 0;
    updateDisplay(); toast(T().tLoan);
  });
  document.getElementById("b-max-shop-specs").addEventListener("click", () => {
    if (!rt) return;
    rt.globalVars.ShopsUpgrade_Specs1 = 100; rt.globalVars.ShopsUpgrade_Specs2 = 100;
    rt.globalVars.ShopsUpgrade_Specs3 = 100; rt.globalVars.ShopsUpgrade_Specs4 = 100;
    toast("✓ 100");
  });
  document.getElementById("b-all-perks").addEventListener("click", () => { const c = unlockAllPerks(); document.getElementById("v-perks").textContent = String(c); toast(`✓ ${c}`); });
  document.getElementById("b-max-skills").addEventListener("click", () => {
    const arr = getArr("ArrayMySkills");
    if (!arr) return;
    for (let y = 0; y < arr.height; y++) for (let z = 0; z < arr.depth; z++) arr.setAt(100, 0, y, z);
    document.getElementById("v-perks").textContent = "100"; toast("✓ 100");
  });
  document.getElementById("b-max-office").addEventListener("click", () => {
    if (!rt) return;
    rt.globalVars.DesignersOfficeLevel = 10; rt.globalVars.ProgrammersOfficeLevel = 10; rt.globalVars.EngineersOfficeLevel = 10;
    toast("✓ Lv.10");
  });
  document.getElementById("b-add-staff").addEventListener("click", () => {
    if (!rt) return;
    rt.globalVars.MyEmployees_Designers += 20; rt.globalVars.MyEmployees_Programmers += 20;
    rt.globalVars.MyEmployees_Engineers += 20; rt.globalVars.MyEmployees_Research += 20; rt.globalVars.MyEmployees_Marketing += 20;
    toast("✓ +20");
  });

  panel.querySelectorAll(".dt-spd").forEach((btn) => btn.addEventListener("click", () => {
    if (!rt) return;
    const s = Number(btn.dataset.spd);
    rt.timeScale = s; saveCfg({ timeScale: s });
    document.getElementById("v-speed").textContent = "x" + s;
    panel.querySelectorAll(".dt-spd").forEach((b) => b.classList.toggle("filled", b === btn));
    toast(`✓ x${s}`);
  }));

  const renderVarList = () => {
    if (!rt || !rt.globalVars) return;
    const q = document.getElementById("i-vsearch").value.trim().toLowerCase();
    const list = document.getElementById("dt-var-list");
    list.innerHTML = "";
    for (const k of Object.keys(rt.globalVars).filter((x) => !q || x.toLowerCase().includes(q)).slice(0, 60)) {
      const row = document.createElement("div");
      row.className = "m3-item";
      row.innerHTML = `<span style="cursor:pointer">${k}</span><span class="m3-val">${rt.globalVars[k]}</span>`;
      row.addEventListener("click", () => { document.getElementById("i-vname").value = k; document.getElementById("i-vval").value = String(rt.globalVars[k]); });
      list.appendChild(row);
    }
  };
  document.getElementById("i-vsearch").addEventListener("input", renderVarList);
  document.getElementById("b-vset").addEventListener("click", () => {
    if (!rt) return;
    const name = document.getElementById("i-vname").value.trim(), raw = document.getElementById("i-vval").value.trim();
    if (!name || !(name in rt.globalVars)) { toast("Not found: " + name); return; }
    const num = Number(raw);
    rt.globalVars[name] = Number.isNaN(num) ? (raw === "true" ? true : raw === "false" ? false : raw) : num;
    renderVarList(); updateDisplay(); toast(`✓ ${name} = ${rt.globalVars[name]}`);
  });

  const drag = document.getElementById("dt-drag");
  let dx = 0, dy = 0, dragging = false;
  drag.addEventListener("mousedown", (e) => {
    if (e.target.closest("button, .m3-dot")) return;
    dragging = true;
    const rect = panel.getBoundingClientRect();
    dx = e.clientX - rect.left; dy = e.clientY - rect.top;
  });
  window.addEventListener("mousemove", (e) => {
    if (!dragging) return;
    panel.style.left = Math.max(0, e.clientX - dx) + "px";
    panel.style.top = Math.max(0, e.clientY - dy) + "px";
    panel.style.right = "auto";
  });
  window.addEventListener("mouseup", () => {
    if (dragging) { dragging = false; saveCfg({ left: panel.style.left, top: panel.style.top }); }
  });
})();
</script>
</body>
"""

GUI_TEXTS = {
    "ru": {
        "title": "Devices Tycoon — MegaMod v5 (Material 3) Installer",
        "sub": "Material Design 3 чит-панель • 10/10 звёзд • Компоненты 2008+ • RU/EN",
        "folder": "Папка с игрой (где лежит Devices Tycoon.exe):",
        "browse": "Обзор...",
        "browse_title": "Выберите папку с игрой Devices Tycoon",
        "ready": "Готов к установке. Перед патчем создаётся автоматический бэкап.",
        "install": "Установить MegaMod v5",
        "uninstall": "Удалить мод (откат)",
        "done_status": "Успешно установлено! Откройте игру и нажмите F2.",
        "done_title": "Готово",
        "restored_status": "Оригинал восстановлен.",
        "restored_title": "Откат выполнен",
        "err_title": "Ошибка",
        "lang_btn": "EN",
    },
    "en": {
        "title": "Devices Tycoon — MegaMod v5 (Material 3) Installer",
        "sub": "Material Design 3 Cheat Panel • 10/10 Stars • 2008+ Unlocker • RU/EN",
        "folder": "Game folder (where Devices Tycoon.exe is located):",
        "browse": "Browse...",
        "browse_title": "Select Devices Tycoon game folder",
        "ready": "Ready to install. An automatic backup is created before patching.",
        "install": "Install MegaMod v5",
        "uninstall": "Uninstall Mod (Restore)",
        "done_status": "Installed successfully! Launch the game and press F2.",
        "done_title": "Success",
        "restored_status": "Original game files restored.",
        "restored_title": "Restored",
        "err_title": "Error",
        "lang_btn": "RU",
    },
}

def install_mod(game_dir: str, lang: str = "ru") -> str:
    dat_path = os.path.join(game_dir, "www", "assets.dat")
    if not os.path.isfile(dat_path):
        raise FileNotFoundError(
            f"Файл www\\assets.dat не найден в:\n{game_dir}"
            if lang == "ru"
            else f"File www\\assets.dat not found in:\n{game_dir}"
        )

    bkp_dir = os.path.join(game_dir, "_mod_backup")
    hdr_bkp = os.path.join(bkp_dir, "assets_header_fdir.bin")
    size_bkp = os.path.join(bkp_dir, "orig_size.txt")
    os.makedirs(bkp_dir, exist_ok=True)

    if not (os.path.isfile(hdr_bkp) and os.path.isfile(size_bkp)):
        with open(dat_path, "rb") as f:
            f.seek(16)
            _, fdir_size, _ = struct.unpack(">4sQI", f.read(16))
            data_start = 16 + 12 + fdir_size + 12
            f.seek(0)
            hdr = f.read(data_start)
            f.seek(0, 2)
            orig_size = f.tell()
        with open(hdr_bkp, "wb") as bf:
            bf.write(hdr)
        with open(size_bkp, "w", encoding="utf-8") as sf:
            sf.write(str(orig_size))

    with open(hdr_bkp, "rb") as bf:
        clean_hdr = bf.read()
    with open(size_bkp, "r", encoding="utf-8") as sf:
        orig_size = int(sf.read().strip())

    with open(dat_path, "r+b") as f:
        f.seek(0)
        f.write(clean_hdr)
        f.truncate(orig_size)

        f.seek(16)
        _, fdir_size, count = struct.unpack(">4sQI", f.read(16))
        data_start = 16 + 12 + fdir_size + 12

        targets = {}
        for _ in range(count):
            entry_pos = f.tell()
            _, off, s1, s2, _, nlen = struct.unpack(">QQQQIB", f.read(37))
            name = f.read(nlen).decode("utf-8", errors="replace")
            if name in ("index.html", "scripts/c3main.js"):
                targets[name] = (entry_pos, off, s1)

        if "index.html" not in targets or "scripts/c3main.js" not in targets:
            raise RuntimeError("index.html or scripts/c3main.js not found in assets.dat")

        _, idx_off, idx_s1 = targets["index.html"]
        f.seek(data_start + idx_off)
        orig_html = f.read(idx_s1).decode("utf-8")
        if "</body>" not in orig_html:
            raise RuntimeError("</body> tag not found in index.html")
        html_bytes = orig_html.replace("</body>", CHEAT_PANEL_V5, 1).encode("utf-8")

        _, c3_off, c3_s1 = targets["scripts/c3main.js"]
        f.seek(data_start + c3_off)
        c3_js = f.read(c3_s1).decode("utf-8")

        needle_rev = "function _readReviewRating(e){"
        if needle_rev in c3_js:
            c3_js = c3_js.replace(
                needle_rev,
                "function _readReviewRating(e){if(globalThis.__dtForceTenStars)return 10;",
                1,
            )

        c3_js, yr_count = re.subn(
            r'o=_getNum(\d*)\("DayTotal",0\)',
            r'o=globalThis.__dtUnlockAllYear?999999:_getNum\1("DayTotal",0)',
            c3_js,
        )
        c3_bytes = c3_js.encode("utf-8")

        cur_pos = orig_size
        for name, data in (("index.html", html_bytes), ("scripts/c3main.js", c3_bytes)):
            entry_pos = targets[name][0]
            new_off = cur_pos - data_start
            new_len = len(data)
            f.seek(cur_pos)
            f.write(data)
            f.seek(entry_pos + 8)
            f.write(struct.pack(">QQQ", new_off, new_len, new_len))
            cur_pos += new_len

        new_blob_size = cur_pos - data_start
        f.seek(16 + 12 + fdir_size + 4)
        f.write(struct.pack(">Q", new_blob_size))

    if lang == "en":
        return f"MegaMod v5 (Material 3) installed!\nYear filter patches: {yr_count}\nassets.dat size: {cur_pos:,} bytes"
    return f"Установлен MegaMod v5 (Material 3)!\nПатчей фильтра года: {yr_count}\nРазмер assets.dat: {cur_pos:,} байт"

def uninstall_mod(game_dir: str, lang: str = "ru") -> str:
    dat_path = os.path.join(game_dir, "www", "assets.dat")
    bkp_dir = os.path.join(game_dir, "_mod_backup")
    hdr_bkp = os.path.join(bkp_dir, "assets_header_fdir.bin")
    size_bkp = os.path.join(bkp_dir, "orig_size.txt")
    if not (os.path.isfile(hdr_bkp) and os.path.isfile(size_bkp)):
        raise FileNotFoundError(
            "Бэкап _mod_backup не найден — возможно, мод не установлен."
            if lang == "ru"
            else "Backup _mod_backup not found — mod may not be installed."
        )
    with open(hdr_bkp, "rb") as bf:
        hdr = bf.read()
    with open(size_bkp, "r", encoding="utf-8") as sf:
        orig_size = int(sf.read().strip())
    with open(dat_path, "r+b") as f:
        f.seek(0)
        f.write(hdr)
        f.truncate(orig_size)
    if lang == "en":
        return f"Original game restored ({orig_size:,} bytes)."
    return f"Игра восстановлена до оригинала ({orig_size:,} байт)."

def auto_find_game() -> str:
    candidates = [
        os.getcwd(),
        os.path.dirname(os.path.abspath(sys.argv[0])),
        r"C:\Program Files (x86)\Steam\steamapps\common\Devices Tycoon",
        r"C:\Program Files\Steam\steamapps\common\Devices Tycoon",
        r"D:\SteamLibrary\steamapps\common\Devices Tycoon",
    ]
    for c in candidates:
        if os.path.isfile(os.path.join(c, "www", "assets.dat")):
            return c
    return ""

def run_gui():
    lang = ["ru"]
    root = tk.Tk()
    root.geometry("560x300")
    root.configure(bg="#111318")
    root.resizable(False, False)

    top_bar = tk.Frame(root, bg="#111318")
    top_bar.pack(fill="x", padx=18, pady=(14, 0))
    tk.Label(top_bar, text="Devices Tycoon — MegaMod v5", font=("Segoe UI", 15, "bold"), fg="#a8c7fa", bg="#111318").pack(side="left")
    lang_btn = tk.Button(top_bar, text="EN", font=("Segoe UI", 9, "bold"), bg="#232730", fg="#a8c7fa", relief="flat", padx=10, pady=3, cursor="hand2")
    lang_btn.pack(side="right")

    sub_lbl = tk.Label(root, font=("Segoe UI", 9), fg="#9da4b4", bg="#111318")
    sub_lbl.pack(pady=(4, 14))

    frm = tk.Frame(root, bg="#191c22", padx=12, pady=12)
    frm.pack(fill="x", padx=20)
    folder_lbl = tk.Label(frm, font=("Segoe UI", 10), fg="#e3e2e6", bg="#191c22")
    folder_lbl.pack(anchor="w")

    path_var = tk.StringVar(value=auto_find_game())
    row = tk.Frame(frm, bg="#191c22")
    row.pack(fill="x", pady=(6, 0))
    tk.Entry(row, textvariable=path_var, font=("Segoe UI", 10), bg="#232730", fg="#e3e2e6", insertbackground="#a8c7fa", relief="flat").pack(side="left", fill="x", expand=True, ipady=5, padx=(0, 8))

    def browse():
        d = filedialog.askdirectory(title=GUI_TEXTS[lang[0]]["browse_title"])
        if d:
            path_var.set(d)

    browse_btn = tk.Button(row, command=browse, bg="#2c313c", fg="#e3e2e6", relief="flat", padx=12, pady=4, cursor="hand2")
    browse_btn.pack(side="right")

    status_var = tk.StringVar()
    tk.Label(root, textvariable=status_var, font=("Segoe UI", 9), fg="#9da4b4", bg="#111318", wraplength=510).pack(pady=(12, 8))

    btns = tk.Frame(root, bg="#111318")
    btns.pack(pady=4)

    def do_install():
        t = GUI_TEXTS[lang[0]]
        try:
            msg = install_mod(path_var.get().strip(), lang[0])
            status_var.set(t["done_status"])
            messagebox.showinfo(t["done_title"], msg)
        except Exception as e:
            messagebox.showerror(t["err_title"], str(e))

    def do_uninstall():
        t = GUI_TEXTS[lang[0]]
        try:
            msg = uninstall_mod(path_var.get().strip(), lang[0])
            status_var.set(t["restored_status"])
            messagebox.showinfo(t["restored_title"], msg)
        except Exception as e:
            messagebox.showerror(t["err_title"], str(e))

    inst_btn = tk.Button(btns, command=do_install, font=("Segoe UI", 10, "bold"), bg="#0842a0", fg="#d3e3fd", relief="flat", padx=18, pady=8, cursor="hand2")
    inst_btn.pack(side="left", padx=8)
    uninst_btn = tk.Button(btns, command=do_uninstall, font=("Segoe UI", 10), bg="#232730", fg="#e3e2e6", relief="flat", padx=14, pady=8, cursor="hand2")
    uninst_btn.pack(side="left", padx=8)

    def apply_gui_lang():
        t = GUI_TEXTS[lang[0]]
        root.title(t["title"])
        sub_lbl.config(text=t["sub"])
        folder_lbl.config(text=t["folder"])
        browse_btn.config(text=t["browse"])
        status_var.set(t["ready"])
        inst_btn.config(text=t["install"])
        uninst_btn.config(text=t["uninstall"])
        lang_btn.config(text=t["lang_btn"])

    def toggle_lang():
        lang[0] = "en" if lang[0] == "ru" else "ru"
        apply_gui_lang()

    lang_btn.config(command=toggle_lang)
    apply_gui_lang()
    root.mainloop()

if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--install":
        print(install_mod(sys.argv[2]))
    elif len(sys.argv) >= 3 and sys.argv[1] == "--uninstall":
        print(uninstall_mod(sys.argv[2]))
    else:
        run_gui()
