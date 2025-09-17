from datasets.dataset_mtl_concat import Generic_MIL_MTL_Dataset


def get_subtying_dataset(task, seed=119, data_dir=None):
    if task == 'Nanfang_cohort1':
        dataset = Generic_MIL_MTL_Dataset(csv_path = '/jhcnas5/Pathology/NanfangHospital/code/NanfangHospital/cohort1/csv/Nanfang_cohort1.csv',
                    data_dir= data_dir, shuffle = False, seed = seed, print_info = True,
                    label_dicts = [{'肠': 0, '肺': 1, '乳腺': 2, '肝': 3, '肾': 4, 'others': 5, '女性生殖系统':6},
                                  {'Primary':0,  'Metastatic':1},
                                  {'女':0, '男':1}],
                    label_cols = ['label', 'site', 'sex'],
                    patient_strat=True,
                   )
    elif task == 'Nanfang_cohort2':
        dataset = Generic_MIL_MTL_Dataset(csv_path = '/jhcnas5/jmabq/Pathology/NanfangHospital/code/NanfangHospital/cohort2/csv/Nanfang_cohort2.csv',
                    data_dir= data_dir, shuffle = False, seed = seed, print_info = True,
                    label_dicts = [{'肠': 0, '肺': 1, '乳腺': 2, '肝': 3, '肾': 4, 'others': 5, '女性生殖系统':6},
                                  {'Primary':0,  'Metastatic':1},
                                  {'女':0, '男':1}],
                    label_cols = ['label', 'site', 'sex'],
                    patient_strat=True,
                   )
                       
    elif task == 'hebeisiyuan':
        dataset = Generic_MIL_MTL_Dataset(csv_path = '/jhcnas5/jmabq/Pathology/NanfangHospital/code/NanfangHospital/cohort_hebeisiyuan/csv/Nanfang_cohort_hebeisiyuan.csv',
                    data_dir= data_dir, shuffle = False, seed = seed, print_info = True,
                    label_dicts = [{'肠': 0, '肺': 1, '乳腺': 2, '肝': 3, '肾': 4, 'others': 5, '女性生殖系统':6},
                                  {'Primary':0,  'Metastatic':1},
                                  {'女':0, '男':1}],
                    label_cols = ['label', 'site', 'sex'],
                    patient_strat=True,
                   )
    elif task == 'Nanfang_cohort4':
        dataset = Generic_MIL_MTL_Dataset(csv_path = '/jhcnas5/jmabq/Pathology/NanfangHospital/code/NanfangHospital/cohort4/csv/Nanfang_cohort4.csv',
                    data_dir= data_dir, shuffle = False, seed = seed, print_info = True,
                    label_dicts = [{'肠': 0, '肺': 1, '乳腺': 2, '肝': 3, '肾': 4, 'others': 5, '女性生殖系统':6},
                                  {'Primary':0,  'Metastatic':1},
                                  {'女':0, '男':1}],
                    label_cols = ['label', 'site', 'sex'],
                    patient_strat=True,
                   )
    else:
        raise NotImplementedError
    return dataset
        