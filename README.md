# 海风站 · GeoSyntax 个人门户

[个人门户](https://geosyntax.github.io/)与[坤舆格物轩博客](https://blog.ghy.ccwu.cc/)共用一套海岸插画、像素字标、昼夜场景和站台电台。门户是可独立构建的 Astro 静态站。

- 点红电车去博客的随笔地图，点灯塔逛开源小卖部，点旅客读个人介绍。橘猫会从时刻表里挑一篇文章。
- 在[发车时刻表](https://geosyntax.github.io/#essays)切换线路。桌面端可预览车票，点标题直接跳转到文章。按 `Ctrl / ⌘ + K` 搜随笔和项目。
- [开源小卖部](https://geosyntax.github.io/#projects)的每一罐对应一个 GitHub 仓库，柜台下方附 Coop 的开发手记和博客里的互动实验。

## 开发与部署

使用 Node.js 22。在项目根目录运行以下命令。

```sh
npm ci
npm run dev
npm run check
npm run build
npm run preview
```

推送到 `main` 后，GitHub Actions 运行检查，构建并将 `dist/` 部署到 GitHub Pages。门户沿用默认域名，不写入博客的 CNAME。

## 更新内容

- `src/data/essays.json` 保存按博客顺序排列的文章索引。新增文章时将对应记录加入列表，沿用博客的文件名、站名、日期、标题、标签、摘要与阅读分钟数。正文和 RSS 由博客发布。首页无需在浏览器里跨域获取文章。
- `src/data/catalog.ts` 管理站址、项目和车次。`src/components/Timetable.astro` 与 `Kiosk.astro` 分别处理车票和小卖部。
- `public/rail/` 存放海岸场景、地图和图标。像素字标用 SVG 绘制。电台曲目在浏览器里合成，点击播放才会发声。
- `src/fonts/` 内的 Kunyu Signs、Kunyu Sans 分别源自缝合像素字体和 Noto Sans SC。授权文件位于 `public/fonts/`。新增文字可以使用后备字体。需要重新裁剪时，执行 `uv run scripts/subset_fonts.py "NotoSansSC[wght].ttf"`，传入 Noto Sans SC 可变字体的本地路径。

公开署名使用 GeoSyntax，通过 GitHub 联系。
