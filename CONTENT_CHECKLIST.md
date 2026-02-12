# Extreme Engineering Challenge 2026 网站内容清单

## 📋 当前状态分析

您的项目基于 IEEE Hackathon 模板，已具备以下功能：
- ✅ 用户注册系统
- ✅ 团队管理系统
- ✅ 硬件库存管理
- ✅ 事件仪表板
- ✅ 基础的Landing页面模板
- ✅ 响应式设计框架 (Materialize CSS)

## 🎯 需要定制的内容

### 1. 文本内容更新

#### Landing页面标题和副标题
**当前位置**: `hackathon_site/event/jinja2/event/landing.html` (第26-34行)
```html
<!-- 需要替换 -->
<h1 class="row header">Hackathon Name</h1>
<h4 class="header s12">Subtitle</h4>
<h5>Location</h5>
```

**应替换为**:
- 标题: "Extreme Engineering Challenge 2026"
- 副标题: "Snowfield Rescue Edition"
- 地点: "CAGB, 6th Floor, Imperial College London"

---

#### About Us 部分
**当前位置**: `hackathon_site/event/jinja2/event/landing.html` (第64-77行)

**需要替换为您提供的信息**:
```
About the Challenge:
Extreme Engineering Challenge is CGCU's flagship hardware makeathon, bringing together 
students from across engineering disciplines to design and prototype solutions inspired 
by extreme-condition scenarios.

This year's theme, Snowfield Rescue, challenges participants to develop robust, practical 
engineering systems suitable for cold, high-risk environments. Teams will work intensively 
over a weekend to transform ideas into functioning prototypes.

The event emphasises:
• Rapid hardware prototyping
• Multidisciplinary collaboration
• Practical problem-solving under constraints
• Iterative testing and refinement
```

---

#### Schedule 部分
**当前位置**: `hackathon_site/event/jinja2/event/landing.html` (第105-156行)

**需要更新为您的实际时间表**:

**Pre-Makeathon Week (16-19 February)**
- Daily skill-building sessions
- Optional but highly recommended
- Locations TBA

**Friday, 20 February**
- 18:00 - Icebreaker & Induction Session
- Location: CAGB, 6th Floor

**Saturday, 21 February**
- 09:00 - Registration & Check-in
- 10:00 - Opening Ceremony
- 11:00 - Makeathon Begins!
- 12:00 - Lunch provided
- 15:00 - Workshop: [TBD]
- 19:00 - Dinner provided
- 23:00 - Venue closes

**Sunday, 22 February**
- 09:00 - Venue opens
- 12:00 - Lunch provided
- 14:00 - Hacking Ends
- 14:30 - Project Submissions
- 15:00 - Judging Begins
- 17:00 - Awards & Closing Ceremony
- 18:00 - Event Ends

**Post-Event (Selected Teams)**
- 6-week prototype development phase
- Week 7: Field testing trip (real snow mountain!)

---

#### FAQ 部分
**当前位置**: `hackathon_site/event/jinja2/event/landing.html` (第160-228行)

**建议的FAQ内容**:

Q: What is a makeathon?
A: A makeathon is a hardware-focused hackathon where teams build physical prototypes. Unlike software hackathons, you'll work with electronics, mechanical systems, sensors, and real materials to create tangible solutions.

Q: Who can participate?
A: The event is open to all Imperial College students from any engineering discipline and year group. No prior competition experience is required!

Q: How much does it cost?
A: The event is completely FREE! We provide all materials, food, refreshments, and prototyping support.

Q: Do I need a team?
A: You can apply individually or with a team (3-5 members). We'll help form teams during the icebreaker session if needed.

Q: What's included?
A: Materials & prototyping support, all meals and refreshments, networking opportunities, prizes for outstanding teams, exclusive merchandise and giveaways.

Q: What should I bring?
A: Bring your student ID, laptop, chargers, and enthusiasm! Optional: personal tools, warm clothing for theme inspiration.

Q: What about the field testing trip?
A: Selected teams will continue into a 6-week development phase, culminating in a real field testing trip to a snow mountain in Week 7. Details will be provided to selected teams.

Q: Are there pre-event workshops?
A: Yes! We're running skill-building sessions from Feb 16-19. They're optional but highly recommended, especially if you're new to hardware prototyping.

---

### 2. 图片素材需求

#### 📁 `/hackathon_site/event/static/event/images/eec2026/`
创建此文件夹用于存放本次活动的专属图片。

**需要的图片**:

1. **hero-banner.jpg/png** (首页主视觉)
   - 尺寸: 1920x1080px 或更大
   - 内容: 雪地救援主题的视觉设计
   - 建议: 工程师在雪地环境、救援设备、或团队协作场景
   - 放置位置: 替换 `landing.svg`

2. **theme-illustration.svg/png** (主题插图)
   - 尺寸: 800x600px
   - 内容: Snowfield Rescue 主题的概念图
   - 建议: 图标化的雪地、救援工具、工程元素

3. **event-photos/** (子文件夹)
   - **过往活动照片** (如有): 至少6-10张
   - 尺寸: 统一尺寸，建议 1200x800px
   - 内容: 往届makeathon的团队工作照、成品展示、颁奖等
   - 用途: 替换页面底部的轮播图 (Carousel)

4. **cgcu-logo.png** (组织logo)
   - 尺寸: 透明背景，300x300px 或 SVG
   - 内容: CGCU官方Logo
   - 用途: 页面Logo展示

5. **eec-logo-2026.svg/png** (活动Logo)
   - 尺寸: 透明背景，建议SVG或高分辨率PNG
   - 内容: EEC 2026 的官方Logo
   - 建议: 包含活动名称、年份、雪花/山脉等主题元素

6. **workshop-preview.jpg** (研讨会预览图)
   - 尺寸: 1200x675px
   - 内容: 技能培训session的场景
   - 可选，用于展示pre-event workshops

7. **field-trip-mockup.jpg** (实地测试场景图)
   - 尺寸: 1200x675px
   - 内容: 雪山、户外测试环境
   - 用途: 突出post-event field testing的吸引力

---

#### 📁 `/hackathon_site/event/static/event/images/sponsors/`
存放赞助商Logo

**需要的文件**:

根据您的赞助商等级准备Logo (透明背景PNG或SVG):

- **Platinum** (铂金级): 2-3家，尺寸 400x200px
- **Gold** (金级): 3-4家，尺寸 300x150px  
- **Silver** (银级): 4-6家，尺寸 200x100px
- **Bronze** (铜级): 6+家，尺寸 150x75px

**当前占位图**: `sponsor.svg` 需要替换为实际赞助商Logo

**示例文件命名**:
- `cgcu-platinum.png`
- `sponsor-name-gold.svg`
- `company-silver.png`

如果目前还没有赞助商，可以先放置:
- CGCU Logo
- Imperial College Logo
- Engineering Faculty Logo

---

#### 📁 `/hackathon_site/event/static/event/images/social/`
社交媒体图标

**需要确保有以下图标** (SVG格式，建议48x48px):
- ✅ `email.svg` 
- ✅ `website.svg`
- ✅ `facebook.svg`
- ✅ `instagram.svg`
- 🆕 `linkedin.svg` (如需要)
- 🆕 `twitter.svg` (如需要)
- 🆕 `whatsapp.svg` (对应您的WhatsApp群聊)

这些图标在页面底部的Contact Us部分使用。

---

### 3. 视频素材

#### 📁 `/hackathon_site/event/static/event/videos/`

**需要的视频**:

1. **promo-video-2026.mp4** (宣传视频)
   - 时长: 1-3分钟
   - 内容: 活动介绍、主题展示、往届精彩回顾
   - 建议: 包含采访、工作场景、成果展示
   - 用途: 替换landing页面的YouTube嵌入视频

2. **previous-year-highlights.mp4** (可选)
   - 时长: 30-90秒
   - 内容: 往届活动高光时刻
   - 用途: 页面中部的展示区域

**或者**:
- 直接上传到YouTube/Vimeo，然后更新页面中的嵌入链接
- 当前占位: `https://www.youtube.com/embed/NpEaa2P7qZI` (需要替换)

---

### 4. 文档和下载资源

#### 📁 `/hackathon_site/media/` 或 `/content-assets/`

**需要准备的文档**:

1. **participant-guide-2026.pdf**
   - 内容: 参与者手册，包含规则、时间表、注意事项
   - 大小: 建议 < 5MB
   - 用途: 供注册后的参与者下载

2. **rules-and-regulations.pdf**
   - 内容: 详细的比赛规则和安全须知
   - 用途: 法律合规和参与者指南

3. **sponsor-package-2026.pdf** (如需要)
   - 内容: 赞助商合作方案
   - 用途: 招商使用

4. **workshop-schedule.pdf**
   - 内容: 2月16-19日的详细workshop时间表和地点
   - 用途: 帮助参与者规划pre-event学习

5. **emergency-contacts.pdf**
   - 内容: 紧急联系方式、医疗支持、场地信息
   - 用途: 安全保障

---

### 5. 配置更新

#### 📝 Settings 文件更新
**文件**: `hackathon_site/hackathon_site/settings/__init__.py`

已配置 ✅:
- HACKATHON_NAME = "Extreme Engineering Challenge"
- REGISTRATION_OPEN_DATE = datetime(2026, 2, 1)
- REGISTRATION_CLOSE_DATE = datetime(2026, 2, 19, 23, 59, 59)
- EVENT_START_DATE = datetime(2026, 2, 21, 9, 0, 0)
- EVENT_END_DATE = datetime(2026, 2, 22, 18, 0, 0)

**建议添加**:
```python
# CGCU specific settings
ORGANIZER_NAME = "The City and Guilds College Union (CGCU)"
EVENT_SUBTITLE = "Snowfield Rescue Edition"
EVENT_LOCATION = "CAGB, 6th Floor, Imperial College London"
WHATSAPP_GROUP = "https://lnkd.in/eqEziXfY"
REGISTRATION_LINK = "https://lnkd.in/e8adUW8u"
```

---

### 6. 样式主题定制

#### 🎨 品牌颜色建议
**文件**: `hackathon_site/event/static/event/styles/scss/_variables.scss`

**当前配色**:
- Primary: #1b3a5c (深蓝)
- Secondary: #e67e22 (橙色)

**Snowfield Rescue 主题配色建议**:
```scss
$colors: (
    primary: #0d47a1,      // 深蓝 (冰雪)
    secondary: #ff6f00,    // 鲜橙 (救援/警示)
    accent: #00b0ff,       // 亮蓝 (科技感)
    ice: #e3f2fd,          // 冰蓝 (背景)
    snow: #ffffff,         // 纯白
    warning: #ff3d00,      // 警示红
);
```

可根据CGCU品牌指南调整。

---

## 📂 完整的文件结构

```
extreme-engineering-challenge/
│
├── content-assets/          [📦 准备内容的临时存放区]
│   ├── images/
│   │   ├── hero-banner.jpg
│   │   ├── theme-illustration.png
│   │   ├── cgcu-logo.png
│   │   ├── eec-logo-2026.svg
│   │   └── event-photos/
│   │       ├── photo-01.jpg
│   │       ├── photo-02.jpg
│   │       └── ...
│   ├── sponsors/
│   │   ├── sponsor-name.png
│   │   └── ...
│   ├── videos/
│   │   └── promo-2026.mp4
│   └── documents/
│       ├── participant-guide.pdf
│       ├── rules.pdf
│       └── workshop-schedule.pdf
│
└── hackathon_site/
    └── event/
        └── static/
            └── event/
                ├── images/
                │   ├── landing.svg              [🔄 替换为hero-banner]
                │   ├── logo.svg                 [🔄 替换为eec-logo-2026]
                │   ├── eec2026/                 [🆕 新建]
                │   │   ├── hero-banner.jpg
                │   │   ├── theme-illustration.png
                │   │   ├── cgcu-logo.png
                │   │   ├── field-trip.jpg
                │   │   └── event-photos/
                │   │       ├── 001.jpg
                │   │       └── ...
                │   ├── sponsors/                [🆕 新建]
                │   │   ├── cgcu.png
                │   │   ├── imperial.png
                │   │   └── [其他赞助商]
                │   └── social/                  [🆕 确保完整]
                │       ├── email.svg
                │       ├── website.svg
                │       ├── facebook.svg
                │       ├── instagram.svg
                │       ├── linkedin.svg
                │       └── whatsapp.svg
                └── videos/                      [🆕 新建]
                    └── promo-2026.mp4
```

---

## ✅ 待办清单

### 高优先级 (启动前必须完成)

- [ ] **更新Landing页面文本**
  - [ ] 标题、副标题、地点
  - [ ] About Us 内容
  - [ ] FAQ 内容
  - [ ] Schedule 详细时间表

- [ ] **准备主视觉图片**
  - [ ] Hero banner (首页大图)
  - [ ] EEC 2026 Logo
  - [ ] CGCU Logo

- [ ] **设置社交媒体链接**
  - [ ] 更新联系邮箱: cgcu@imperial.ac.uk ✅
  - [ ] WhatsApp群聊链接 ✅
  - [ ] 社交媒体账号 (Facebook, Instagram, etc.)

- [ ] **赞助商信息**
  - [ ] 收集赞助商Logo
  - [ ] 更新赞助商区域

### 中优先级 (增强用户体验)

- [ ] **视频内容**
  - [ ] 制作/上传宣传视频
  - [ ] 更新YouTube嵌入链接

- [ ] **往届活动照片**
  - [ ] 收集6-10张高质量照片
  - [ ] 更新轮播图 (Carousel)

- [ ] **文档准备**
  - [ ] 参与者手册
  - [ ] Workshop详细时间表
  - [ ] 紧急联系文档

### 低优先级 (可选优化)

- [ ] **品牌定制**
  - [ ] 调整网站配色匹配CGCU品牌
  - [ ] 添加自定义字体 (如有)

- [ ] **额外页面内容**
  - [ ] 往届统计数据 (如: "2020 Hackathon stats")
  - [ ] 评委介绍
  - [ ] 奖品展示

- [ ] **SEO优化**
  - [ ] 添加meta描述
  - [ ] Open Graph图片
  - [ ] 结构化数据

---

## 🎯 具体文件放置指南

### 立即可以放置的内容:

1. **主视觉图片** → 替换 `hackathon_site/event/static/event/images/landing.svg`
   - 或放入 `hackathon_site/event/static/event/images/eec2026/hero-banner.jpg`
   - 然后更新 `landing.html` 第52行的引用

2. **Logo** → 替换 `hackathon_site/event/static/event/images/logo.svg`
   - 或放入 `hackathon_site/event/static/event/images/eec2026/eec-logo-2026.svg`

3. **赞助商Logo** → `hackathon_site/event/static/event/images/sponsors/`
   - 一个Logo一个文件
   - 命名规范: `sponsor-name.png` 或 `.svg`

4. **社交媒体图标** → `hackathon_site/event/static/event/images/social/`
   - 确保有: email.svg, website.svg, facebook.svg, instagram.svg, whatsapp.svg

5. **活动照片** → `hackathon_site/event/static/event/images/eec2026/event-photos/`
   - 命名: `001.jpg`, `002.jpg`, ... 或 `descriptive-name.jpg`
   - 统一尺寸，建议1200x800px或16:9比例

6. **文档文件** → `hackathon_site/media/` 或通过Django Admin上传
   - PDF格式
   - 文件名使用小写和连字符: `participant-guide-2026.pdf`

7. **视频文件** → 两种方式:
   - 本地: `hackathon_site/event/static/event/videos/promo-2026.mp4`
   - 推荐: 上传到YouTube，然后更新landing.html中的嵌入链接

---

## 🔄 下一步行动

1. **收集必需的内容素材** (从清单中标记的高优先级项开始)
2. **将素材放入对应文件夹** (按照上面的指南)
3. **更新HTML模板** (修改landing.html中的文本和图片引用)
4. **更新配置文件** (settings/__init__.py)
5. **测试网站** (本地运行并检查所有内容显示正确)
6. **优化和润色** (样式调整、响应式测试)

---

## 💡 建议和技巧

### 图片优化:
- 使用工具如 TinyPNG, ImageOptim 压缩图片
- 大型背景图不超过500KB
- Logo使用SVG格式以获得最佳缩放效果

### 内容撰写:
- 保持语言一致性 (英文为主)
- 突出独特卖点 (雪地救援主题、实地测试机会)
- 明确行动号召 (CTA): "Register Now", "Join the Challenge"

### 用户体验:
- 确保日期、时间、地点信息清晰可见
- 多次提及免费、包含餐食等吸引点
- 强调不需要经验、欢迎所有工程学科

### 技术建议:
- 图片使用懒加载提升性能
- 添加图片alt文本提升可访问性
- 测试移动端显示效果

---

## 📞 需要帮助？

如果您在准备内容时有任何问题，或需要帮助修改代码，请随时询问！

生成时间: 2026-02-11
项目: Extreme Engineering Challenge 2026
组织: CGCU, Imperial College London
