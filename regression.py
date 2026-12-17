import numpy as np
import csv
import calendar
import random
import Test_api
from datetime import timedelta


def solve_double_regress(table):
    # [ [revenue, ясность, температура], ] - rev = y, ясн = x1, темп = x2
    # [ [revenue, day_predict, weather_predict], ] - rev = y, dayp = x1, weatp = x2
    for i in table:
        x1x1 = i[1] ** 2
        x2x2 = i[2] ** 2
        x1y = i[1] * i[0]
        x2y = i[2] * i[0]
        x1x2 = i[1] * i[2]
        yy = i[0] ** 2
        i.extend([x1x1, x2x2, x1y, x2y, x1x2, yy])
    table = np.array(table, dtype=np.float64)
    last_line = [sum(table[:, 0]), sum(table[:, 1]),
                 sum(table[:, 2]), sum(table[:, 3]),
                 sum(table[:, 4]), sum(table[:, 5]),
                 sum(table[:, 6]), sum(table[:, 7]),
                 sum(table[:, 8])]

    # составим матрицы для решения линейного уравнения
    matrix = np.array(
        [[len(table), last_line[1], last_line[2]],
         [last_line[1], last_line[3], last_line[7]],
         [last_line[2], last_line[7], last_line[4]]]
    )
    v = np.array([last_line[0], last_line[5], last_line[6]])  # y = k0 + k1x1 + k2x2.Массив с коэффициентами на выходе
    k0 = np.linalg.solve(matrix, v)[0]
    k1 = np.linalg.solve(matrix, v)[1]
    k2 = np.linalg.solve(matrix, v)[2]
    return k0, k1, k2


def calc_equations(f, s, date_from, date_to):       # f - файл с днями(sales)
    day_table = []
    reader = csv.reader(f)
    next(reader)     # пропускаем заголовок
    for line in reader:
        data = line[0].split(';')
        # date = data[0].split('-')
        # a = [int(calendar.weekday(int(date[-1]), int(date[-2]), int(date[-3]))), int(data[2])]
        a = [int(data[1]), int(data[2])]
        day_table.append(a)

    day_table = np.array(day_table)
    x = day_table[:, 0]
    y = day_table[:, 1]
    numerator = sum((x - np.average(x)) * (y - np.average(y)))
    denominator = sum((x - np.average(x)) ** 2)

    b1 = numerator / denominator
    b0 = np.average(y) - b1 * np.average(x)

    weather_table = []
    reader = csv.reader(s)
    next(reader)  # пропускаем заголовок
    count = 0
    for line in reader:
        weather_data = line[0].split(';')
        b = [y[count], int(weather_data[2]), int(weather_data[1])]
        weather_table.append(b)
        count += 1

    #weather_table = [[y[i], random.randint(1, 7), random.randint(5, 30)] for i in range(len(y))]    # пока так
    c0, c1, c2 = solve_double_regress(weather_table)    # c1 - коэффициент, отвечающий за критерий чистоты неба

    end_table = []
    for i, line in enumerate(weather_table):
        day_predict = b0 + b1*x[i]
        weather_predict = c0 + c1*line[1] + c2*line[2]
        end_table.append([y[i], day_predict, weather_predict])

    e0, e1, e2 = solve_double_regress(end_table)        # e1 - отвечает за предсказание по дню, e2 - по погоде

    return get_future(b0, b1, c0, c1, c2, e0, e1, e2, date_from, date_to)


def get_future(b0, b1, c0, c1, c2, e0, e1, e2, date_from, date_to):
    result_table = []
    from_api_table = Test_api.forecast()
    # заполним нужными датами массив
    req_date = []
    for i in range((date_to - date_from).days + 1):
        req_date.append(date_from + timedelta(days=i))
    req_date = [str(i) for i in req_date]

    for i in from_api_table:
        if i[0] in req_date:
            f_date = i[0]
            day = calendar.weekday(int(f_date[0:4]), int(f_date[5:7]), int(f_date[8:10])) + 1
            heaven = i[1]
            temp = i[2]

            fday_predict = b0 + b1*day
            fw_predict = c0 + c1*heaven + c2*temp

            future = e0 + e1*fday_predict + e2*fw_predict

            result_table.append([i[0], round(future)])
    return result_table


def main_f(filename_first, filename_second, date_from, date_to):
    with open(filename_first, 'r') as f, open(filename_second, 'r') as s:
        return calc_equations(f, s, date_from, date_to)
