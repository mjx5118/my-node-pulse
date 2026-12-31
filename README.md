# NodePulse

> GitHub 节点自动聚合、延迟检测与失效服务器自动清理工作台（每日 03:00 自动更新）

## 快速入口

- **交互管理网页**：[https://mjx5118.github.io/my-node-pulse/](https://mjx5118.github.io/my-node-pulse/)
- **Base64 订阅链接（推荐导入客户端）**：`https://raw.githubusercontent.com/mjx5118/my-node-pulse/main/sub_base64.txt`
- **纯文本节点列表**：`https://raw.githubusercontent.com/mjx5118/my-node-pulse/main/nodes.txt`
- **状态 JSON**：`https://raw.githubusercontent.com/mjx5118/my-node-pulse/main/status.json`

## 最新状态

| 指标 | 数值 |
| :--- | :--- |
| 最后更新时间 | `2027-01-01 07:56:19 (UTC+8)` |
| 启用订阅源数 | 6 |
| 总抓取节点数 | 506 |
| 存活可用节点 | **186** |
| 已自动移除失效 | 320 |
| 平均 TCP 延迟 | 105 ms（阈值 `800 ms`） |

## 协议分布

| 协议 | 存活数量 |
| :--- | :--- |
| `SS` | 156 |
| `VLESS` | 20 |
| `VMESS` | 10 |

## 延迟最低 Top 15

| # | 协议 | 服务器地址 | TCP 延迟 |
| :--- | :--- | :--- | :--- |
| 1 | `SS` | `66.163.122.95:19999` | **5 ms** |
| 2 | `SS` | `67.220.95.38:19999` | **5 ms** |
| 3 | `SS` | `142.202.49.109:19999` | **5 ms** |
| 4 | `SS` | `66.163.122.94:19999` | **6 ms** |
| 5 | `SS` | `23.154.136.236:19999` | **6 ms** |
| 6 | `SS` | `142.202.49.108:19999` | **6 ms** |
| 7 | `SS` | `23.154.136.231:19999` | **6 ms** |
| 8 | `SS` | `38.107.226.194:19999` | **6 ms** |
| 9 | `SS` | `15.204.247.206:4444` | **9 ms** |
| 10 | `SS` | `216.152.149.158:19999` | **11 ms** |
| 11 | `SS` | `169.197.141.94:19999` | **11 ms** |
| 12 | `SS` | `169.197.141.53:19999` | **11 ms** |
| 13 | `VMESS` | `67.220.95.49:1270` | **12 ms** |
| 14 | `SS` | `66.163.123.20:19999` | **12 ms** |
| 15 | `SS` | `38.86.135.116:19999` | **12 ms** |

<details>
<summary>展开复制 Top 15 节点链接</summary>

```text
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@66.163.122.95:19999#%D8%A7%DA%AF%D9%87%20%D9%85%DB%8C%D8%AE%D9%88%D8%A7%DB%8C%20%D9%82%D8%B7%D8%B9%20%D9%86%D8%B4%DB%8C%20%D8%AC%D9%88%DB%8C%D9%86%20%D8%B4%D9%88%20%3A%20%40farsiproxy
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@67.220.95.38:19999#%F0%9F%92%8E%DB%8C%DA%A9%D9%85%D8%A7%D9%87%D9%87%2060%20%D8%AA%D9%88%D9%85%D9%86%7C%40BaleNet_robot%F0%9F%92%8E
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0%3D@142.202.49.109:19999#%40V2rayng_Fast
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@66.163.122.94:19999#%E2%9C%85%40vmessprotocol
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@23.154.136.236:19999#%40flyv2ray
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@142.202.49.108:19999#%D8%A7%DA%AF%D9%87%20%D9%85%DB%8C%D8%AE%D9%88%D8%A7%DB%8C%20%D9%82%D8%B7%D8%B9%20%D9%86%D8%B4%DB%8C%20%D8%AC%D9%88%DB%8C%D9%86%20%D8%B4%D9%88%20%3A%20%40farsiproxy
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@23.154.136.231:19999#%E2%9A%A1%40BaleNet%20%7C%20%DA%86%D9%86%D9%84%20%DA%A9%D8%A7%D9%86%D9%81%DB%8C%DA%AF%20%D8%B1%D8%A7%DB%8C%DA%AF%D8%A7%D9%86%E2%9A%A1%EF%B8%8F
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@38.107.226.194:19999#%DA%A9%D8%A7%D9%86%D8%A7%D9%84%20%D8%AA%D9%84%DA%AF%D8%B1%D8%A7%D9%85%DB%8C%20%D9%85%D8%A7%20%F0%9D%99%AB%F0%9D%9F%AE%F0%9D%99%A7%F0%9D%99%96%F0%9D%99%AE%F0%9D%99%89%F0%9D%99%82_%F0%9D%99%88%F0%9D%99%96%F0%9D%99%A9%F0%9D%99%A8%F0%9D%99%AA%F0%9D%99%A7%F0%9D%99%9E%40
ss://YWVzLTI1Ni1nY206cEtFVzhKUEJ5VFZUTHRN@15.204.247.206:4444#%40iguanaVPN-12
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@216.152.149.158:19999#%D8%A7%DA%AF%D9%87%20%D9%85%DB%8C%D8%AE%D9%88%D8%A7%DB%8C%20%D9%82%D8%B7%D8%B9%20%D9%86%D8%B4%DB%8C%20%D8%AC%D9%88%DB%8C%D9%86%20%D8%B4%D9%88%20%3A%20%40farsiproxy
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@169.197.141.94:19999#%40@AhuraNetChannel
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@169.197.141.53:19999#%F0%9F%92%8E%DB%8C%DA%A9%D9%85%D8%A7%D9%87%D9%87%2060%20%D8%AA%D9%88%D9%85%D9%86%7C%40BaleNet_robot%F0%9F%92%8E
vmess://eyJ2IjogIjIiLCAicHMiOiAi8J+HuvCfh7hVU18xMF9AU3VyZmJvYXJkdjJyYXkiLCAiYWRkIjogIjY3LjIyMC45NS40OSIsICJwb3J0IjogIjEyNzAiLCAiaWQiOiAiNWMwNDBmMWQtNDVkYi00M2JkLThkNDYtZTQ5NTBlNDMzNzM1IiwgImFpZCI6ICIwIiwgInNjeSI6ICJhdXRvIiwgIm5ldCI6ICJ0Y3AiLCAidHlwZSI6ICJub25lIiwgImhvc3QiOiAieG1maGxweS5jb20iLCAicGF0aCI6ICIiLCAidGxzIjogInRscyIsICJzbmkiOiAieG1maGxweS5jb20ifQ==
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@66.163.123.20:19999#%DA%A9%D8%A7%D9%86%D8%A7%D9%84%20%D8%AA%D9%84%DA%AF%D8%B1%D8%A7%D9%85%DB%8C%20%D9%85%D8%A7%20%F0%9D%99%AB%F0%9D%9F%AE%F0%9D%99%A7%F0%9D%99%96%F0%9D%99%AE%F0%9D%99%89%F0%9D%99%82_%F0%9D%99%88%F0%9D%99%96%F0%9D%99%A9%F0%9D%99%A8%F0%9D%99%AA%F0%9D%99%A7%F0%9D%99%9E%40
ss://YWVzLTI1Ni1nY206WlJwZ2FCZUd4dEVOSVhndmhwa1pCS3o5R25XUlMyZFljeDlPK2EyaXdOND0@38.86.135.116:19999#%E2%9C%85%40vmessprotocol
```

</details>
