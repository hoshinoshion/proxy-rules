// 规则详情页：在规则内容里查找
const find = document.getElementById("find");
if (find) {
  const blocks = [...document.querySelectorAll(".entries")].map((el) => ({ el, open: el.open, items: [...el.querySelectorAll("li")] }));
  find.addEventListener("input", () => {
    const w = find.value.trim().toLowerCase();
    let any = false;
    for (const b of blocks) {
      let hit = false;
      for (const li of b.items) { li.hidden = !li.textContent.toLowerCase().includes(w); hit ||= !li.hidden; }
      b.el.hidden = !hit;
      b.el.open = w ? true : b.open;
      any ||= hit;
    }
    document.getElementById("none").hidden = any;
  });
}
