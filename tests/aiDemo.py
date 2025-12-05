import os
import dashscope
from dashscope import Generation
from http import HTTPStatus
import csv
import io

# 【配置】建议将 API KEY 设置在环境变量中，或者直接替换下方的字符串
# os.environ['DASHSCOPE_API_KEY'] = 'sk-1c82372bc99943dcbca43229d41e539c'
dashscope.api_key = os.getenv('DASHSCOPE_API_KEY') or "err"


class TestCaseGenerator:
    def __init__(self, model_name='qwen3-max'):
        self.model_name = model_name

    def generate(self, requirement):
        """
        调用 Qwen-max 生成测试用例
        """
        # 构建提示词 (Prompt Engineering)
        # 关键点：强制模型只输出 CSV 格式，不要包含 Markdown 标记或其他废话
        prompt = f"""
        **角色**：你是一位拥有 10 年经验的资深 QA 工程师。
        **任务**：根据以下需求生成全面的测试用例。
        **需求内容**：
        {requirement}

        **输出要求**：
        1. 必须覆盖：正向路径、异常路径、边界值、安全场景。
        2. **格式严格限制**：请直接输出 CSV 格式的数据，不要使用 markdown 代码块（```csv），不要包含任何开场白或结束语。
        3. CSV 表头必须包含：用例ID,测试模块,测试场景,前置条件,测试步骤,测试数据,预期结果,优先级

        开始生成：
        """

        messages = [
            {'role': 'system', 'content': '你是一个严谨的测试专家，只输出标准格式的数据。'},
            {'role': 'user', 'content': prompt}
        ]

        print("正在请求 Qwen3-max 模型生成用例，请稍候...")

        try:
            response = Generation.call(
                model=self.model_name,
                messages=messages,
                result_format='message',  # 设置返回格式
            )

            if response.status_code == HTTPStatus.OK:
                content = response.output.choices[0].message.content
                return content
            else:
                print(f"请求失败: Code {response.code} - {response.message}")
                return None

        except Exception as e:
            print(f"发生异常: {e}")
            return None

    def save_to_csv(self, content, filename="test_cases.csv"):
        """
        将生成的文本清洗并保存为 CSV 文件
        """
        if not content:
            return

        # 简单的清洗：有时候模型还是会带上 ```csv，这里做一个容错处理
        cleaned_content = content.replace("```csv", "").replace("```", "").strip()

        try:
            with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
                f.write(cleaned_content)
            print(f"✅ 成功！测试用例已保存至: {os.path.abspath(filename)}")
        except Exception as e:
            print(f"保存文件失败: {e}")


# --- 使用示例 ---

if __name__ == '__main__':
    # 1. 实例化生成器
    generator = TestCaseGenerator()

    # 2. 定义你的需求（可以是简单的描述，也可以是复杂的逻辑）
    my_requirement = """
    功能：用户登录接口
    地址：POST /api/login
    参数：
    - phone: 必填，11位手机号
    - code: 必填，4位数字验证码
    逻辑：
    - 手机号未注册自动注册
    - 验证码有效期 5 分钟
    - 验证码错误 3 次锁定账号 10 分钟
    """

    # 3. 执行生成
    result_text = generator.generate(my_requirement)

    # 4. 打印预览并保存
    if result_text:
        print("-" * 30)
        print("模型返回预览:\n", result_text[:200] + "...\n(内容较长已截断)")
        print("-" * 30)

        generator.save_to_csv(result_text, "login_test_cases.csv")
# api_key = os.environ.get('DASHSCOPE_API_KEY')
# 还可以将key直接配置在此处
dashscope.api_key = "sk-e****93d4****"
# 封装模型响应函数
def get_response(messages):
    response = dashscope.Generation.call(
        model='deepseek-v3',
        messages=messages,
        result_format='message'  # 将输出设置为message形式
    )
    return response
review = '特别喜欢这款产品，使用起来很方便。'
messages=[
    {"role": "system", "content": "帮我判断产品表达的意思是正向还是负向，回复请用一个词语：正向 或者 负向"},
    {"role": "user", "content": review}
  ]
response = get_response(messages)
response.output.choices[0].message.conten
# print(response.output.choices[0].message.content)