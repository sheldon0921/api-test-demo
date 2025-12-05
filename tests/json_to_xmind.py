import xmind
import json


def json_to_xmind(json_path, output_path):
    # 加载JSON文件
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # 提取关键数据
    diagram = data['diagram']['elements']
    root_title = diagram.get('title', 'Central Topic')
    nodes = diagram.get('children', [])

    # 创建XMind工作簿
    workbook = xmind.load(output_path)
    sheet = workbook.getPrimarySheet()
    sheet.setTitle(root_title)
    root_topic = sheet.getRootTopic()
    root_topic.setTitle(root_title)

    # 递归添加子节点
    def add_children(parent_topic, children):
        for node in children:
            title = node.get('title', 'Untitled')
            child = parent_topic.addSubTopic()
            child.setTitle(title)
            if 'children' in node:
                add_children(child, node['children'])

    add_children(root_topic, nodes)
    xmind.save(workbook, output_path)


if __name__ == '__main__':
    json_to_xmind('/Users/wanggenggeng/Desktop/autocode/auto/tests/input.json', '/Users/wanggenggeng/Desktop/autocode/auto/tests/output.xmind')