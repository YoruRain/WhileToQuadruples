import tkinter as tk
from tkinter import scrolledtext, messagebox


# S -> 'WHILE' C 'DO' A
# C -> E R E | 'NOT' E | E 'AND' E | E 'OR' E
# R -> '>' | '<' | '>=' | '<=' | '==' | '!='
# A -> id '=' E
# E -> T | T '+' E | T '-' E
# T -> F | F '*' T | F '/' T
# F -> id | num | '(' E ')'
# id -> [a-zA-Z][a-zA-Z0-9]*
# num -> [0-9]+
# 递归下降分析


class Stack:
	"""自定义栈类"""
	
	def __init__(self):
		self.__length = 0   # 记录栈内元素数量
		self.__data = []    # 用一个列表来表示栈
		

	def push(self, x):
		"""入栈"""
		if x == '':
			messagebox.showinfo("Error", "进栈元素不能为空!")
		else:
			self.__data.append(x)
			self.__length += 1
	

	def pop(self):
		"""出栈"""
		self.__length = len(self.__data)
		if self.__length == 0:
			messagebox.showinfo("Error", "栈已空，不能pop!")
		else:
			self.__length -= 1
			res = self.__data.pop(self.__length)
			return res
			

	def to_string(self):
		"""栈的所有内容以字符串形式返回"""
		return ''.join(self.__data)
	

	def top(self):
		"""查看栈顶元素"""
		self.__length = len(self.__data)
		if self.__length == 0:
			messagebox.showinfo("警告", "栈已空!")
		else:
			print()

class TokenType:
    """单词类别类"""
    WHILE = 'WHILE'
    DO = 'DO'
    END = 'END'
    ID = 'ID'
    NUMBER = 'NUMBER'
    RELOP = 'RELOP'
    ASSIGN = 'ASSIGN'
    ADD = 'ADD'
    SUB = 'SUB'
    MUL = 'MUL'
    DIV = 'DIV'
    LPAREN = 'LPAREN'
    RPAREN = 'RPAREN'
    AND = 'AND'
    OR = 'OR'
    NOT = 'NOT'
    EOF = 'EOF'


class Token:
    """二元序列类，标记格式为(单词类别, 单词属性)"""
    def __init__(self, type, value):
        self.type = type
        self.value = value

    def __repr__(self):
        return f"Token({self.type}, '{self.value}')"


class Lexer:
    """词法分析器"""
    def __init__(self, input_text: str):
        self.input_text = input_text.upper()  # 将输入转成大写
        self.position = 0  # 初始化当前位置为0

        # 当前字符，为输入字符串的position索引处字符。如果输入为None，则赋值None
        self.current_char: str = self.input_text[self.position] if self.input_text else None

    def advance(self):
        """前进一个字符"""
        self.position += 1
        if self.position < len(self.input_text):  # 未越界
            self.current_char = self.input_text[self.position]
        else:
            self.current_char = None


    def skip_whitespace(self):
        """跳过空白字符"""
        while self.current_char and self.current_char.isspace():
            self.advance()


    def skip_comment(self):
        """跳过注释"""
        if self.current_char == '/' and self.peek() == '/':
            while self.current_char and self.current_char != '\n':
                self.advance()
            self.advance()


    def peek(self):
        """查看下一个字符"""
        peek_pos = self.position + 1
        if peek_pos < len(self.input_text):
            return self.input_text[peek_pos]
        else:
            return None
        

    def _id(self):
        """识别标识符或关键字"""
        result = ''
        while self.current_char and (self.current_char.isalnum() or self.current_char == '_'):
            result += self.current_char
            self.advance()

        if result == 'WHILE':
            return Token(TokenType.WHILE, result)
        
        elif result == 'DO':
            return Token(TokenType.DO, result)
        
        elif result == 'END':
            return Token(TokenType.END, result)
        
        elif result == 'AND':
            return Token(TokenType.AND, result)
        
        elif result == 'OR':
            return Token(TokenType.OR, result)
        
        elif result == 'NOT':
            return Token(TokenType.NOT, result)
        
        else:
            return Token(TokenType.ID, result)

    def number(self):
        """识别数字"""
        result = ''
        while self.current_char and self.current_char.isdigit():
            result += self.current_char
            self.advance()
        return Token(TokenType.NUMBER, result)

    def relop0(self):
        """识别关系和赋值运算符"""
        if self.current_char == '=':
            self.advance()
            if self.current_char == '=':
                self.advance()
                return Token(TokenType.RELOP, '==')
            return Token(TokenType.ASSIGN, '=')
        
        elif self.current_char == '!':
            self.advance()
            if self.current_char == '=':
                self.advance()
                return Token(TokenType.RELOP, '!=')
            
        elif self.current_char == '<':
            self.advance()
            if self.current_char == '=':
                self.advance()
                return Token(TokenType.RELOP, '<=')
            return Token(TokenType.RELOP, '<')
        
        elif self.current_char == '>':
            self.advance()
            if self.current_char == '=':
                self.advance()
                return Token(TokenType.RELOP, '>=')
            return Token(TokenType.RELOP, '>')

    def relop(self):
        """识别关系和赋值运算符"""
        if self.current_char == '=':
            self.advance()
            if self.current_char == '=':
                self.advance()
                return Token(TokenType.RELOP, '==')
            return Token(TokenType.ASSIGN, '=')
        
        elif self.current_char == '!':
            self.advance()
            if self.current_char == '=':
                self.advance()
                return Token(TokenType.RELOP, '!=')
            
        elif self.current_char == '<':
            self.advance()
            if self.current_char == '=':
                self.advance()
                return Token(TokenType.RELOP, '<=')
            return Token(TokenType.RELOP, '<')
        
        elif self.current_char == '>':
            self.advance()
            if self.current_char == '=':
                self.advance()
                return Token(TokenType.RELOP, '>=')
            return Token(TokenType.RELOP, '>')


    def get_next_token(self):
        """识别下一个标记"""
        while self.current_char:
            if self.current_char.isspace():
                self.skip_whitespace()
                continue  # 是空格，则跳过，继续识别下一个非空格字符

            if self.current_char == '/' and self.peek() == '/':
                self.skip_comment()
                continue    
            
            if self.current_char.isalpha() or self.current_char == '_':
                return self._id()  # 字符是字母或下划线，则考虑识别标识符或关键字

            if self.current_char.isdigit():
                num_token = self.number()
                if self.current_char and (self.current_char.isalpha() or self.current_char == '_'):
                    # 如果数字后跟字母或下划线，则为非法标识符，报错
                    raise Exception(f"词法分析错误：非法标识符“{num_token.value}{self.current_char}”")
                return num_token

            if self.current_char in '=!<>':
                return self.relop()

            if self.current_char == '+':
                self.advance()
                return Token(TokenType.ADD, '+')

            if self.current_char == '-':
                self.advance()
                return Token(TokenType.SUB, '-')

            if self.current_char == '*':
                self.advance()
                return Token(TokenType.MUL, '*')

            if self.current_char == '/':
                self.advance()
                return Token(TokenType.DIV, '/')

            if self.current_char == '(':
                self.advance()
                return Token(TokenType.LPAREN, '(')

            if self.current_char == ')':
                self.advance()
                return Token(TokenType.RPAREN, ')')

            raise Exception(f'词法分析错误：未知字符“{self.current_char}”')

        return Token(TokenType.EOF, None)
    



class Parser:
    """语法分析器"""
    def __init__(self, lexer):
        self.lexer: Lexer = lexer  # 词法分析器
        self.current_token = self.lexer.get_next_token()  # 获取第一个标记
        self.quadruples = []  # 四元式列表
        self.temp_count = 0


    def error(self, message):
        """报告错误"""
        line_num = self.lexer.position // 70 + 1  # 简单计算行号
        col_num = self.lexer.position % 70 + 1  # 简单计算列号
        raise Exception(f'语法分析错误（行 {line_num}, 列 {col_num}）：{message}')


    def eat(self, token_type):
        """判断当前标记类型是否为预期类型，是则获取下一个标记"""
        if self.current_token.type == token_type:
            self.current_token = self.lexer.get_next_token()
        else:
            self.error(f'预期获得“{token_type}”，但得到“{self.current_token.type}”')


    def new_temp(self):
        """生成临时变量名"""
        self.temp_count += 1
        return f'T{self.temp_count}'


    def program(self):
        """解析程序"""
        self.stmt_list()


    def stmt_list(self):
        """解析语句列表"""
        while self.current_token.type in (TokenType.WHILE, TokenType.ID):
            self.stmt()


    def stmt(self):
        """解析单个语句"""
        if self.current_token.type == TokenType.WHILE:
            self.while_stmt()  # 进入WHILE语句解析
        elif self.current_token.type == TokenType.ID:
            self.assign_stmt()  # 进入赋值语句解析
        else:
            self.error('预期得到语句')


    def while_stmt(self):
        """解析WHILE语句"""
        self.eat(TokenType.WHILE)  # 获取下一标记
        start_label = len(self.quadruples)  # 记录WHILE的起始位置
        condition = self.condition()  # 解析条件表达式

        self.eat(TokenType.DO)  # 先匹配DO，然后获取下一标记
        jump_quad = len(self.quadruples)  # 记录跳转位置

        # 条件跳转四元式，为判断条件不成立时的跳转位置
        self.quadruples.append(('JUMP_IF_FALSE', condition, '_', '_'))  # 条件跳转四元式
        self.stmt_list()  # 解析循环体
        # self.eat(TokenType.END)  # 匹配END关键字

        # 无条件跳转四元式，即WHILE循环的起点
        self.quadruples.append(('JUMP', '_', '_', start_label))  # 无条件跳转四元式

        # 更新之前添加的条件跳转四元式的目标位置为当前四元式列表的长度，即循环结束后的位置
        self.quadruples[jump_quad] = ('JUMP_IF_FALSE', condition, '_', len(self.quadruples))  # 更新跳转位置


    def assign_stmt(self):
        """解析赋值语句"""
        var_name = self.current_token.value  # 变量名
        self.eat(TokenType.ID)  # 匹配标识符名
        self.eat(TokenType.ASSIGN)  # 匹配赋值符号'='
        expr = self.expr()  # 解析表达式

        # 将赋值语句的四元式加入列表
        self.quadruples.append(('=', expr, '_', var_name))  # 赋值语句的四元式


    def condition(self):
        """解析条件表达式"""
        left = self.expr()  # 解析左侧表达式

        # 由于解析表达式完毕后会自动前进到下一标记，故此时的标记即为操作符标记
        while self.current_token.type in (TokenType.RELOP, TokenType.AND, TokenType.OR):
            token = self.current_token
            if token.type == TokenType.RELOP:
                self.eat(TokenType.RELOP)
            elif token.type == TokenType.AND:
                self.eat(TokenType.AND)
            elif token.type == TokenType.OR:
                self.eat(TokenType.OR)
            right = self.expr()  # 解析右侧表达式
            temp = self.new_temp()  # 生成新临时变量名
            self.quadruples.append((token.value, left, right, temp))  # 条件表达式四元式
            left = temp

        if self.current_token.type == TokenType.NOT:
            token = self.current_token
            self.eat(TokenType.NOT)
            right = self.expr()
            temp = self.new_temp()
            self.quadruples.append((token.value, left, right, temp))
            left = temp

        return left


    def expr(self):
        """解析表达式"""
        left = self.term()  # 解析左侧项
        while self.current_token.type in (TokenType.ADD, TokenType.SUB):
            token = self.current_token
            if token.type == TokenType.ADD:
                self.eat(TokenType.ADD)
            elif token.type == TokenType.SUB:
                self.eat(TokenType.SUB)
            right = self.term()  # 解析右侧项
            temp = self.new_temp()  # 生成新临时变量名
            self.quadruples.append((token.value, left, right, temp))  # 四元式
            left = temp
        return left


    def term(self):
        """解析项"""
        left = self.factor()  # 解析左侧因子
        while self.current_token.type in (TokenType.MUL, TokenType.DIV):
            token = self.current_token
            if token.type == TokenType.MUL:
                self.eat(TokenType.MUL)
            elif token.type == TokenType.DIV:
                self.eat(TokenType.DIV)
            right = self.factor()  # 解析右侧因子
            temp = self.new_temp()  # 生成新临时变量名
            self.quadruples.append((token.value, left, right, temp))  # 四元式
            left = temp
        return left


    def factor(self):
        """解析因子"""
        token = self.current_token
        if token.type == TokenType.ID:
            self.eat(TokenType.ID)
            return token.value
        
        elif token.type == TokenType.NUMBER:
            self.eat(TokenType.NUMBER)
            return token.value
        
        elif token.type == TokenType.LPAREN:
            self.eat(TokenType.LPAREN)
            expr = self.expr()
            self.eat(TokenType.RPAREN)
            return expr
        else:
            self.error('预期得到因子')


    def parse(self):
        """启动解析过程，并返回生成的四元式"""
        self.program()
        return self.quadruples


class Application(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("WHILE 语句翻译器")
        self.geometry("600x600")

        self.create_widgets()

    def create_widgets(self):
        grammar_label = tk.Label(self, text="WHILE 语句的文法:", font=("微软雅黑", 14))
        grammar_label.pack()

        grammar_text = """S -> 'WHILE' C 'DO' A
C -> E R E | 'NOT' E | E 'AND' E | E 'OR' E
R -> '>' | '<' | '>=' | '<=' | '==' | '!='
A -> id '=' E
E -> T | T '+' E | T '-' E
T -> F | F '*' T | F '/' T
F -> id | num | '(' E ')'
id -> [a-zA-Z][a-zA-Z0-9]*
num -> [0-9]+"""


        grammar_display = tk.Label(self, text=grammar_text, font=("Fira Code", 12), justify='left')
        grammar_display.pack(pady=10)

        frame = tk.Frame(self)
        frame.pack()

        input_label = tk.Label(frame, text="输入 WHILE 语句：", font=("微软雅黑", 12))
        input_label.pack(side='left', padx=120)

        generate_button = tk.Button(frame, text="生成四元式", command=self.generate_quadruples)
        generate_button.pack(side='right')

        self.input_text = tk.Text(self, height=3, width=70, font=('Fira Code', 10))
        self.input_text.pack(pady=10)

        output_label = tk.Label(self, text="四元式输出：", font=("微软雅黑", 12))
        output_label.pack(pady=10)

        self.output_display = scrolledtext.ScrolledText(self, width=70, height=15, font=('Fira Code', 10))
        self.output_display.pack()
        self.output_display.config(state=tk.DISABLED)

    def generate_quadruples(self):
        self.output_display.config(state=tk.NORMAL)
        self.output_display.delete('1.0', tk.END)
        input_text = self.input_text.get("1.0", tk.END).strip()

        try:
            lexer = Lexer(input_text)
            parser = Parser(lexer)
            with open("quadruples.txt", 'w') as f:
                quadruples = parser.parse()
                for quad in quadruples:
                    self.output_display.insert(tk.END, f"{quad}\n")
                    f.write(f"{quad}\n")
        except Exception as e:
            messagebox.showerror("错误", str(e))

        self.output_display.config(state=tk.DISABLED)



if __name__ == "__main__":
    app = Application()
    app.mainloop()
