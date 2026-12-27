// 规则列表原来在首页，带筛选条件的旧链接转到规则页
if (/[?&](q|cat)=/.test(location.search)) location.replace(`/rules/${location.search}`);
