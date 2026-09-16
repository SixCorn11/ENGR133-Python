import math as m
import statistics as s
def main():
     a = 8
     b = 3**(a/3)
     c = m.cos(m.sqrt(b))
     d = m.floor(13*c)
     e = 613 % (d)
     values = [a, b, c, d, e]
     mean = s.mean(values)
     median = s.median(values)
     maximum = max(values)
     range = max(values) - min(values)
     stdev = s.stdev(values)
     print(f"Mean: {mean:.4f}")
     print(f"Median: {median:.4f}")
     print(f"Maximum: {maximum:.4f}")
     print(f"Range: {range:.4f}")      
     print(f"Standard Deviation: {stdev:.4f}")   
if __name__ == "__main__":
    main()
