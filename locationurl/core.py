import logging
from django.utils.translation import gettext_lazy as _

# 核心导入
from plugin import InvenTreePlugin
from plugin.mixins import PanelMixin, SettingsMixin
from stock.models import StockItem

logger = logging.getLogger("inventree")


class LocationURLPlugin(PanelMixin, SettingsMixin, InvenTreePlugin):
    # 插件元数据
    NAME = "LocationURL"
    SLUG = "locationurl"
    TITLE = "库存位置外部链接"
    AUTHOR = "YourName"
    DESCRIPTION = "在零件页面显示所属位置的 URL 按钮"
    VERSION = "1.0.0"

    # 配置项：定义元数据的 Key
    SETTINGS = {
        "LOCATION_URL_KEY": {
            "name": _("元数据键名"),
            "description": _("存储在库存位置元数据中的键名"),
            "default": "external_link",
        },
    }

    def get_custom_panels(self, view, obj):
        """
        通过这个方法直接注入 HTML 内容
        """
        panels = []

        # 检查当前页面是否为 StockItem
        if isinstance(obj, StockItem):
            loc = obj.location
            # 只有当零件有位置时才继续
            if loc:
                key = self.get_setting("LOCATION_URL_KEY")
                # 获取位置元数据中的 URL
                target_url = loc.get_metadata(key)

                if target_url:
                    # 直接构造 HTML 字符串
                    html_content = f"""
                    <div class='alert alert-block alert-info'>
                        <h4>外部链接</h4>
                        <p>此库存位置关联了外部资源：<strong>{loc.name}</strong></p>
                        <br>
                        <a href='{target_url}' target='_blank' class='btn btn-primary'>
                            <span class='fas fa-external-link-alt'></span> 立即访问位置 URL
                        </a>
                    </div>
                    """

                    panels.append({
                        "title": "位置链接",
                        "icon": "fa-map-marker-alt",
                        "content": html_content,
                    })

        return panels
