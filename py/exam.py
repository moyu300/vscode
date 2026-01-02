import os
from bs4 import BeautifulSoup, NavigableString

def parse_questions(file_path):
    """
    解析指定的HTML文件，提取题目信息。

    :param file_path: HTML文件的路径
    :return: 一个包含题目信息的字典列表
    """
    file_path = file_path.strip('\'"')
    
    if not os.path.exists(file_path):
        print(f"错误：文件 '{file_path}' 不存在。请检查路径是否正确。")
        return []

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            html_content = f.read()
    except Exception as e:
        print(f"读取文件时出错: {e}")
        return []

    soup = BeautifulSoup(html_content, 'lxml')
    questions_data = []

    # 正确的题目区块选择器是 'div' 且 class 包含 'questionLi'
    question_blocks = soup.find_all('div', class_='questionLi')

    if not question_blocks:
        print("错误：在文件中没有找到任何 class='questionLi' 的题目区块。")
        return []

    for block in question_blocks:
        question_info = {
            "题号": "N/A",
            "题内容": "N/A",
            "题目选项": [],
            "正确答案": "N/A",
            "解析": "N/A"
        }

        # 1. 提取题号和题内容
        title_tag = block.find('h3', class_='mark_name')
        if title_tag:
            # 提取题号 (如 "1." "30." "74.")
            full_title_text = title_tag.get_text(strip=True)
            question_info["题号"] = full_title_text.split('.')[0]
            
            # 提取题内容
            content_tag = title_tag.find('span', class_='qtContent')
            if content_tag:
                question_info["题内容"] = content_tag.get_text(strip=True, separator='\n')

        # 3. 提取题目选项 (主要针对单选题和多选题)
        options_ul = block.find('ul', class_='mark_letter')
        if options_ul:
            options_li = options_ul.find_all('li', class_='workTextWrap')
            for li in options_li:
                question_info["题目选项"].append(li.get_text(strip=True))

        # 4. 提取正确答案 (适配所有题型)
        answer_tags = block.find_all(class_='rightAnswerContent')
        if answer_tags:
            answers = []
            for tag in answer_tags:
                # 使用 .stripped_strings 来获取所有非空文本并用换行符连接
                answer_text = "\n".join(tag.stripped_strings)
                answers.append(answer_text)
            question_info["正确答案"] = "\n".join(answers)

        # 5. 提取解析
        analysis_tag = block.find('span', class_='qtAnalysis')
        if analysis_tag:
            analysis_text = analysis_tag.get_text(strip=True)
            question_info["解析"] = analysis_text if analysis_text != '无' else "N/A"
        
        questions_data.append(question_info)

    return questions_data

if __name__ == "__main__":
    # 请将文件路径修改为您自己的路径，或使用下面的 input 方式
    file_path = "D:\\code\\vscode\\py\\测试题.html"
    # file_path = input("请输入HTML文件的完整路径: ")
    
    all_questions = parse_questions(file_path)

    if all_questions:
        print(f"\n成功从 '{file_path}' 中提取到 {len(all_questions)} 道题目。\n")
        for i, q in enumerate(all_questions, 1):
            print(f"------------------- 题目 {q.get('题号', i)} -------------------")
            print(f"【题内容】: {q['题内容']}")
            
            if q['题目选项']:
                print("【选项】:")
                for opt in q['题目选项']:
                    print(f"  {opt}")
            
            print(f"【正确答案】: {q['正确答案']}")
            print(f"【解析】: {q['解析']}")
            print("\n")
    else:
        print("未能提取到任何题目信息。请检查文件路径或文件内容。")