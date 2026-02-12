# 内容素材放置指南

## 🗂️ 文件放置映射表

从 `content-assets/` 到网站目录的映射关系：

| 准备区位置 | → | 网站实际位置 | 用途 |
|-----------|---|-------------|------|
| `content-assets/images/hero-banner.jpg` | → | `hackathon_site/event/static/event/images/eec2026/hero-banner.jpg` | 首页主图 |
| `content-assets/images/eec-logo-2026.svg` | → | `hackathon_site/event/static/event/images/eec2026/eec-logo-2026.svg` | 活动Logo |
| `content-assets/images/cgcu-logo.png` | → | `hackathon_site/event/static/event/images/eec2026/cgcu-logo.png` | 组织Logo |
| `content-assets/images/event-photos/*.jpg` | → | `hackathon_site/event/static/event/images/eec2026/event-photos/` | 轮播图照片 |
| `content-assets/sponsors/*.png` | → | `hackathon_site/event/static/event/images/sponsors/` | 赞助商Logo |
| `content-assets/videos/promo-2026.mp4` | → | `hackathon_site/event/static/event/videos/promo-2026.mp4` | 宣传视频 |
| `content-assets/documents/*.pdf` | → | `hackathon_site/media/` | 可下载文档 |

## 📥 快速复制命令

准备好素材后，可以使用以下命令批量复制：

```bash
# 从项目根目录执行

# 复制图片
cp content-assets/images/hero-banner.jpg hackathon_site/event/static/event/images/eec2026/
cp content-assets/images/eec-logo-2026.* hackathon_site/event/static/event/images/eec2026/
cp content-assets/images/cgcu-logo.* hackathon_site/event/static/event/images/eec2026/
cp -r content-assets/images/event-photos/* hackathon_site/event/static/event/images/eec2026/event-photos/

# 复制赞助商Logo
cp content-assets/sponsors/* hackathon_site/event/static/event/images/sponsors/

# 复制视频
cp content-assets/videos/*.mp4 hackathon_site/event/static/event/videos/

# 复制文档
cp content-assets/documents/*.pdf hackathon_site/media/
```

## 🔍 验证文件

复制后，验证文件是否正确放置：

```bash
# 检查图片
ls -lh hackathon_site/event/static/event/images/eec2026/
ls -lh hackathon_site/event/static/event/images/sponsors/

# 检查视频
ls -lh hackathon_site/event/static/event/videos/

# 检查文档
ls -lh hackathon_site/media/
```

## 📝 在HTML中引用

文件放置后，在模板中的引用路径：

### 静态文件（图片、视频）
```html
<!-- EEC 2026 图片 -->
<img src="{{ static('event/images/eec2026/hero-banner.jpg') }}" alt="Hero Banner"/>
<img src="{{ static('event/images/eec2026/eec-logo-2026.svg') }}" alt="EEC 2026 Logo"/>

<!-- 往届照片 -->
<img src="{{ static('event/images/eec2026/event-photos/001.jpg') }}" alt="Event Photo"/>

<!-- 赞助商 -->
<img src="{{ static('event/images/sponsors/sponsor-name.png') }}" alt="Sponsor"/>

<!-- 视频 -->
<video src="{{ static('event/videos/promo-2026.mp4') }}" controls></video>
```

### Media文件（上传的文档）
```html
<!-- PDF下载链接 -->
<a href="{{ url_for('media', filename='participant-guide-2026.pdf') }}" download>
    Download Participant Guide
</a>
```

## ⚠️ 注意事项

1. **文件权限**：确保文件有正确的读取权限
   ```bash
   chmod 644 hackathon_site/event/static/event/images/**/*
   ```

2. **静态文件收集**（生产环境）：
   ```bash
   cd hackathon_site
   python manage.py collectstatic
   ```

3. **缓存清理**：如果更新了图片但浏览器显示旧的，清除浏览器缓存或强制刷新（Ctrl+Shift+R）

4. **文件大小**：确保图片已压缩，避免影响加载速度

## ✅ 准备好了？

素材放置完成后，告诉我：
> "素材已放置好，请帮我更新网站代码"

我会帮您：
1. 更新Landing页面HTML，引用新的图片和内容
2. 修改文本内容
3. 配置赞助商展示
4. 集成视频
5. 添加文档下载链接
