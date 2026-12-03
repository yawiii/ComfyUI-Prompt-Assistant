import logging
from . import server
from .utils.common import get_plugin_version

from comfy_api.latest import io, ComfyExtension

# 导入所有重构后的 V3 节点
from .node.translate_node import PromptTranslate
from .node.image_caption_node import ImageCaptionNode
from .node.kontext_preset_node import KontextPresetNode
from .node.expand_node import PromptExpand
from .node.video_caption_node import VideoCaptionNode

WEB_DIRECTORY = "./js"

# 初始化版本号（只读，不向插件目录写入任何文件）
VERSION = get_plugin_version()

# 禁用httpx的详细日志，避免打断单行动态显示
logging.getLogger("httpx").setLevel(logging.WARNING)

# 打印初始化信息
print(f"✨提示词小助手 V{VERSION} 已启动")

# =========================================================================
# ComfyUI V3 API 扩展注册机制
# =========================================================================

class PromptAssistantExtension(ComfyExtension):
    """
    Prompt Assistant 组件的扩展类
    通过 get_node_list 方法向系统注册所有 V3 节点
    """
    async def get_node_list(self) -> list[type[io.ComfyNode]]:
        return [
            ImageCaptionNode,
            KontextPresetNode,
            PromptTranslate,
            PromptExpand,
            VideoCaptionNode,
        ]

async def comfy_entrypoint() -> PromptAssistantExtension:
    """
    V3 模块的入口函数，由 ComfyUI 启动时自动调用
    替代了旧的 NODE_CLASS_MAPPINGS 和 NODE_DISPLAY_NAME_MAPPINGS
    """
    return PromptAssistantExtension()
