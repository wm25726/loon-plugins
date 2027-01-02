// 2024-06-14 11:04
const url = $request.url;
const args = (typeof $argument !== "undefined" && $argument && typeof $argument === "object") ? $argument : {};
let obj;
try { obj = JSON.parse($response.body); } catch (_) { $done({}); }

if (url.includes("/buffer/hotList")) {
    if (obj.result) {
        delete obj.result.topBanner;
        if (args.hidePlayed && Array.isArray(obj.result.data)) {
            obj.result.data = obj.result.data.filter(item =>
                !(item && item.type === "act" && item.data && item.data.actType && item.data.actType.name === "你玩过的"));
        }
    }
}

if (url.includes("/nav/getBottomNav")) {
    const hide = [];
    if (args.hidePost) hide.push("发帖");
    if (args.hideSection) hide.push("专区");
    if (args.hideRating) hide.push("评分");
    if (hide.length && obj.result && obj.result.normals && Array.isArray(obj.result.normals.navItems)) {
        obj.result.normals.navItems = obj.result.normals.navItems.filter(item => !(item && hide.includes(item.name)));
    }
}

if (url.includes("/mang/preview/banners")) {
    delete obj.data;
}

if (url.includes("/bplapi/user/v1/more")) {
    if (obj.result) delete obj.result.vipInfo;
}

if (url.includes("/basketballapi/news/v3/tab")) {
    const hide = [];
    if (args.hideTactics) hide.push("战术百科");
    if (args.hide2KGame) hide.push("2K手游");
    if (hide.length && Array.isArray(obj.result)) {
        obj.result = obj.result.filter(item => !(item && hide.includes(item.name)));
    }
}

$done({ body: JSON.stringify(obj) });
