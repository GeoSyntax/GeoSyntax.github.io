import essays from './essays.json';

export const blog = 'https://blog.ghy.ccwu.cc';
export const github = 'https://github.com/GeoSyntax';
export const posts = essays.map((post, index) => ({
  ...post,
  issue: 'KY' + String(essays.length - index).padStart(3, '0'),
  href: blog + '/posts/' + post.id + '/',
  line: post.id.startsWith('network-') ? 'network' : 'archive',
}));

export const projects = [
  { title: '会话时光机', repo: 'dsh-plugin-time-machine', can: 0,
    description: '给代码和会话一起存档，回到改动前，再试一条路。' },
  { title: '论坛助手', repo: 'linuxdo-bot', can: 1,
    description: '订阅 Linux.do 关键词，用本地知识库找回读过的帖子。' },
  { title: '遥感工作台', repo: 'idl-rag', can: 4,
    description: '把遥感文档和 IDL 代码放到手边，边查资料边写程序。' },
  { title: '自动字幕', repo: 'bilibili-auto-subtitle', can: 3,
    description: '在 B 站播放页给视频补上字幕，遇到生词随时停下来核对。' },
  { title: '校招雷达', repo: 'xiaozhaogw', can: 2,
    description: '把新开放的校招岗位收进同一块看板，省下挨个刷新的时间。' },
  { title: '三维场景编辑器', repo: 'threejs-scene-editor', can: 5,
    description: '在浏览器里摆放物体、调整视角，搭一座自己的小场景。' },
].map(project => ({ ...project, href: github + '/' + project.repo }));

export const coop = posts.find(post => post.id === 'coop-desktop-ui-tree')!;
