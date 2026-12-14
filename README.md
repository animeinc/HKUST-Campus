# 清水湾校园漫游 · 0.49

香港科技大学清水湾校园的非官方三维重建。可从红鸟广场进入大堂，沿教学廊和扶梯走向逸夫演艺中心，也可在海滨、宿舍外和运动场之间自由切换。场景中有根据影像推定的细节，不适合实地导航。

## 浏览

使用支持 WebGL 2 和 DecompressionStream 的近期桌面浏览器。拖动旋转，滚轮缩放，双击靠近。按 W、A、S、D 移动，按 H 返回全景。点击问号查看步行及自动导览说明。

## 静态部署

整个目录是静态站点，保留文件名和相对位置，使 index.html 位于站点根目录。使用 HTTP 或 HTTPS 访问。首次加载会下载约 230 MiB 的压缩模型和配套资源，解压后需更多内存。使用 GitHub Pages 时注意带宽配额。

## 权利与来源

**© 2026 [@animeinc](https://github.com/animeinc)** · [CC BY-NC-SA 4.0](LICENSE.txt) · [第三方来源与权利](NOTICE.txt)

本版原创内容（模型、场景编排、交互和代码）采用[知识共享 署名-非商业性使用-相同方式共享 4.0 国际许可](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.zh-hans)（CC BY-NC-SA 4.0），以 [LICENSE.txt](LICENSE.txt) 中的英文法律文本为准。在署名、非商业使用的前提下，可以复制、改编本版原创内容，制作并免费分享游戏等衍生作品；发布改编作品须采用相同许可。

作者保留全部版权，可自行商用或另行授权。收费、广告、内购、商业赞助等商业用途，请事先取得作者书面授权。校徽、红鸟雕塑、地图数据等第三方内容不在本许可范围内，需单独核对适用条款，见 [NOTICE.txt](NOTICE.txt)。第三方软件见 [Three.js](THREE-LICENSE.txt) 和 [three-mesh-bvh](BVH-LICENSE.txt)（MIT）。

推荐署名如下，并注明是否作了改动。用于游戏时，欢迎在片尾或制作人员页以及下载页署名。

> 三维场景《清水湾校园漫游》v0.49 · © 2026 @animeinc · https://github.com/animeinc/HKUST-Campus · CC BY-NC-SA 4.0

## 用于游戏

在此目录运行 `python3 unpack.py`，Windows 可用 `py -3 unpack.py`。脚本使用 Python 3.9+ 标准库，逐片核对 [SHA-256](SHA256SUMS)，在上级目录生成 CWB-049.glb，拒绝覆盖同名文件。也可以指定输出路径，如 `python3 unpack.py ../map.glb`。无需重新上传解包文件。仅提取模型时需要全部 map 分片、脚本、校验清单和许可声明。

在支持 glTF 2.0 的工具中导入 GLB。建议先在 Blender 按区域拆分，保留顶点色，按游戏需要制作低模、碰撞体和导航网格。网页程序树、动态水面、机位、移动逻辑及运行时细节切换不会自动导入。此包不含可编辑的母工程、建模脚本、实拍资料或内部审核文件。
