def main(x:int) -> bool:
    if x < 0:
            return False
    else:
        temp = x
        result = 0
        while temp > 0:
            result = result * 10 + temp % 10
            temp = temp // 10
    
        return result==x

print(main(121))