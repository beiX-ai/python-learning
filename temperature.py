def c_to_f(c):
    return c * 9 / 5 + 32

def f_to_c(f):
    return (f - 32) * 5 / 9

while True:
    s = input("输入温度（如 25C 或 77F，q 退出）：").strip().upper()
    if s == "Q":
        break
    try:
        if s.endswith("C"):
            c = float(s[:-1])
            print(f"{c:.1f}°C = {c_to_f(c):.1f}°F")
        elif s.endswith("F"):
            f = float(s[:-1])
            print(f"{f:.1f}°F = {f_to_c(f):.1f}°C")
        else:
            print("格式不对，请写 25C 或 77F")
    except ValueError:
        print("不是数字，重来")
input("按回车退出")