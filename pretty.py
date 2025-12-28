import random
from typing import Union

HELP = """
    ╔══════════════════════════════════════════════════════════╗
    ║                ANSI颜色转义序列速查表                    ║
    ╠═══════════════╦═════════════════╦═══════════════════════╣
    ║    类型       ║     前景色       ║       背景色          ║
    ╠═══════════════╬═════════════════╬═══════════════════════╣
    ║               ║ \\033[30m 黑     ║ \\033[40m 黑背景       ║
    ║               ║ \\033[31m 红     ║ \\033[41m 红背景       ║
    ║   基础16色    ║ \\033[32m 绿     ║ \\033[42m 绿背景       ║
    ║   (30-37,     ║ \\033[33m 黄     ║ \\033[43m 黄背景       ║
    ║   40-47,      ║ \\033[34m 蓝     ║ \\033[44m 蓝背景       ║
    ║   90-97,      ║ \\033[35m 洋红   ║ \\033[45m 洋红背景     ║
    ║   100-107)    ║ \\033[36m 青     ║ \\033[46m 青背景       ║
    ║               ║ \\033[37m 白     ║ \\033[47m 白背景       ║
    ╠═══════════════╬═════════════════╬═══════════════════════╣
    ║               ║                  ║                       ║
    ║   亮色        ║ \\033[90m 灰亮   ║ \\033[100m 灰亮背景    ║
    ║   (90-97,     ║ \\033[91m 红亮   ║ \\033[101m 红亮背景    ║
    ║   100-107)    ║ \\033[92m 绿亮   ║ \\033[102m 绿亮背景    ║
    ║               ║ \\033[93m 黄亮   ║ \\033[103m 黄亮背景    ║
    ╠═══════════════╬═════════════════╬═══════════════════════╣
    ║               ║                  ║                       ║
    ║   256色       ║ \\033[38;5;{n}m  ║ \\033[48;5;{n}m       ║
    ║   (0-255)     ║ n=0-255         ║ n=0-255               ║
    ╠═══════════════╬═════════════════╬═══════════════════════╣
    ║               ║                  ║                       ║
    ║   24位真彩色  ║ \\033[38;2;R;G;Bm║ \\033[48;2;R;G;Bm     ║
    ║   (1600万色)  ║ R,G,B=0-255     ║ R,G,B=0-255           ║
    ╠═══════════════╬═════════════════╬═══════════════════════╣
    ║               ║ \\033[1m 粗体    ║ \\033[4m 下划线       ║
    ║   样式        ║ \\033[2m 暗淡    ║ \\033[5m 闪烁        ║
    ║   (可组合)    ║ \\033[3m 斜体    ║ \\033[7m 反色        ║
    ║               ║ \\033[9m 删除线  ║ \\033[8m 隐藏        ║
    ╚═══════════════╩═════════════════╩═══════════════════════╝

    🔧 组合示例:
        \\033[1;31;42m 粗体红字绿背景 \\033[0m
        \\033[4;38;5;214;48;2;30;30;60m 下划线橙色256色+深蓝真彩背景 \\033[0m

    📝 重置所有样式: \\033[0m 或 \\033[m
    """


class RGB:
    def __init__(self, r, g, b):
        self.r = r
        self.g = g
        self.b = b

    def __repr__(self):
        return f"R: {self.r}; G: {self.g}; B:{self.b})"

    def getTuple(self):
        return tuple((self.r, self.g, self.b))

    def getDict(self):
        return {'R': self.r, 'G': self.g, 'B': self.b}

    def get256(self):
        return 16 + 36 * (int(self.r/255*5)) + 6 * (int(self.g/255*5)) + (int(self.b/255*5))

    def __getitem__(self, item):
        if isinstance(item, int):
            return self.getTuple()[item]
        elif isinstance(item, str):
            return self.getDict()[item.upper()]
        else:
            if (x := random.randint(1,3)) == 1: raise KeyError(f'{item} is not a valid key')
            elif x == 2: raise IndexError(f'{item} is not a valid index')
            elif x == 3: raise TypeError(f'{item} is not a valid type')
            return None


_COLOR_MAP = {
    '!': 30, '@': 31, '#': 32, '$': 33,
    '%': 34, '^': 35, '&': 36, '*': 37,
    '`': 0,
    '<black>': 30, '<red>': 31, '<green>': 32, '<yellow>': 33,
    '<blue>': 34, '<magenta>': 35, '<cyan>': 36, '<white>': 37
}


def getPretty(text: str) -> str:
    ls = []
    for part in text.split('+'):
        if not part:
            continue
        for symbol in _COLOR_MAP.keys():
            if part.startswith(symbol):
                if isinstance(_COLOR_MAP[symbol], int) and part.endswith(symbol):
                    ls.append(f'\033[{_COLOR_MAP[symbol] + 60};1m{part[len(symbol):-len(symbol)]}\033[0m')
                    break
                elif isinstance(_COLOR_MAP[symbol], str) and part.endswith(symbol):
                    ls.append(f'\033[{_COLOR_MAP[symbol]};1m{part[len(symbol):-len(symbol)]}\033[0m')
                    break
                else:
                    ls.append(f'\033[{_COLOR_MAP[symbol]}m{part[len(symbol):]}\033[0m')
                    break

    return ''.join(ls)


def printPretty(tags: str):
    print(getPretty(tags))


def interface(symbol, code: Union[int, str, RGB]):
    if isinstance(code, RGB):
        str_ = f'38;2;{code['r']};{code['g']};{code['b']}'
        _COLOR_MAP.update({symbol: str_})
    else:
        _COLOR_MAP.update({symbol: code})


def getColormap() -> dict:
    return _COLOR_MAP

def to256ansi(code256) -> str:
    return f'38;5;{code256}'