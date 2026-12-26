// 在页面显示之前套用选过的外观，避免闪一下。没选过时跟随系统
(() => {
  let theme = null;
  try { theme = localStorage.getItem("theme"); } catch { /* 禁用了存储，跟随系统 */ }
  if (theme === "light" || theme === "dark") document.documentElement.dataset.theme = theme;
})();
