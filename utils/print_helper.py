import pandas as pd

test_list = [
    1,2
]

test_dic = {
    'retrain_link'  : 0,
    'retrain_times' : 1,
    'target_tx' : 4,
    'target_rx' : 4,
}


def test_series_print():
    series = pd.Series(test_dic)
    print(series)

    series.name = 'value'
    series.index.name = 'info'
    series.to_csv('test.csv')
    series.to_excel('test.xlsx')

    print(series)

    return

pd.Series(test_list,index=[1,2])


test_series_print()





#todo: scada 平台的数据管理系统