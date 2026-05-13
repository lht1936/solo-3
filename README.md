# 📊 机器资源监控系统

一个简单易用的跨平台机器资源监控系统，支持监控 macOS 和 Linux 的 CPU 和内存使用情况。

## ✨ 功能特性

- 🖥️ **跨平台支持**：兼容 macOS 和 Linux 系统
- 📈 **实时监控**：每分钟自动采集一次 CPU 和内存数据
- 💾 **数据持久化**：使用 SQLite 存储历史数据
- 🌐 **Web 界面**：直观的 Web 界面展示趋势图
- 🔍 **时间过滤**：支持按时间范围筛选历史数据
- 📊 **统计功能**：自动计算选定时间段的平均使用率

## 🚀 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 启动服务

```bash
python app.py
```

### 3. 访问 Web 界面

在浏览器中打开：http://localhost:5001

## 📁 项目结构

```
solo-3/
├── app.py              # Flask Web 应用主文件
├── collector.py        # 系统资源采集模块
├── database.py         # SQLite 数据库操作模块
├── requirements.txt    # Python 依赖列表
├── monitor.db          # SQLite 数据库文件（自动生成）
└── templates/
    └── index.html      # Web 前端页面
```

## 🔧 API 接口

- `GET /` - Web 界面
- `GET /api/hosts` - 获取所有监控的主机列表
- `GET /api/metrics?hostname=xxx&start_time=xxx&end_time=xxx` - 获取指定主机的监控数据
- `GET /api/average?hostname=xxx&start_time=xxx&end_time=xxx` - 获取指定主机的平均统计数据

## 💡 使用说明

1. **选择主机**：在下拉菜单中选择要查看的机器
2. **设置时间范围**：使用日期时间选择器设置查询范围
3. **查看趋势**：图表会实时显示 CPU 和内存的使用趋势
4. **查看统计**：顶部卡片显示选定时间段的平均使用率和数据点数

## 🔄 多机器监控

要监控多台机器，只需在每台机器上运行采集器并将数据发送到中央服务器（需要自行扩展网络传输功能）。当前版本默认监控本地机器。

## ⚠️ 注意事项

- 这是一个开发版本，请勿直接用于生产环境
- 如需生产部署，建议使用 Gunicorn + Nginx 等生产级 WSGI 服务器
- 数据库文件会随时间增长，建议定期清理或归档

## 📝 License

MIT License
