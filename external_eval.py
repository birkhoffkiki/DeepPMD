from __future__ import print_function
import argparse
import torch
import os
import pandas as pd
from utils.utils import get_simple_loader
from utils.file_utils import save_pkl, load_pkl
from datasets import get_subtying_dataset
from utils.eval_utils_mtl_concat import initiate_model
from utils.core_utils_mtl_concat import Accuracy_Logger
import numpy as np


# Training settings
parser = argparse.ArgumentParser(description='TOAD Evaluation Script')
parser.add_argument('--data_root_dir', type=str, help='data directory')
parser.add_argument('--ckpt_path', type=str,)
parser.add_argument('--results_dir', type=str, default='./results',
                    help='relative path to results folder, i.e. '+
                    'the directory containing models_exp_code relative to project root (default: ./results)')
parser.add_argument('--save_dir', type=str, default=None,
                    help='experiment code to save eval results')
parser.add_argument('--splits_dir', type=str, default=None,
                    help='splits directory, if using custom splits other than what matches the task (default: None)')
parser.add_argument('--n_classes', type=int)
parser.add_argument('--micro_average', action='store_true', default=True, 
                    help='use micro_average instead of macro_avearge for multiclass AUC')
parser.add_argument('--split', type=str, choices=['train', 'val', 'test', 'all'], default='test')
parser.add_argument('--task', type=str)
parser.add_argument('--dim', type=int, default=1024, help='the dimension of the feature vector (default: 1024)')
parser.add_argument('--use_age', action='store_true', default=False, help='use age')
parser.add_argument('--use_sex', action='store_true', default=False, help='use sex')
parser.add_argument('--drop_out', action='store_true', default=True,
                    help='whether model uses dropout')

args = parser.parse_args()

device=torch.device("cuda" if torch.cuda.is_available() else "cpu")
os.makedirs(args.save_dir, exist_ok=True)
assert os.path.isdir(args.splits_dir)
dataset = get_subtying_dataset(args.task, seed=0, data_dir=args.data_root_dir)
datasets_id = {'train': 0, 'val': 1, 'test': 2, 'all': -1}

if __name__ == "__main__":

    csv_path = '{}/splits_{}.csv'.format(args.splits_dir, 0)
    datasets = dataset.return_splits(from_id=False, csv_path=csv_path)
    split_dataset = datasets[datasets_id[args.split]]
    
    loader = get_simple_loader(split_dataset)
    model = initiate_model(args, ckpt_path=args.ckpt_path)
    # infer
    cls_logger = Accuracy_Logger(n_classes=args.n_classes)
    site_logger = Accuracy_Logger(n_classes=2)
    print('samples:', len(loader))
    
    all_cls_probs = np.zeros((len(loader), args.n_classes))
    all_cls_labels = np.zeros(len(loader))
    all_site_probs = np.zeros((len(loader), 2))
    all_site_labels = np.zeros(len(loader))
    all_sexes = np.zeros(len(loader))

    slide_ids = loader.dataset.slide_data['slide_id']
    patient_results = {}
    for batch_idx, (data, label, site, sex, age) in enumerate(loader):
        data =  data.to(device)
        label = label.to(device)
        site = site.to(device)
        sex = sex.float().to(device)
        age = age.float().to(device)/50. # normlize

        print(sex)
        slide_id = slide_ids.iloc[batch_idx]
        with torch.no_grad():
            model_results_dict = model(data, sex, age, return_features=True)

        logits, Y_prob, Y_hat  = model_results_dict['logits'], model_results_dict['Y_prob'], model_results_dict['Y_hat']
        site_logits, site_prob, site_hat = model_results_dict['site_logits'], model_results_dict['site_prob'], model_results_dict['site_hat']

        cls_logger.log(Y_hat, label)
        site_logger.log(site_hat, site)
        cls_probs = Y_prob.cpu().numpy()
        all_cls_probs[batch_idx] = cls_probs
        all_cls_labels[batch_idx] = label.item()

        all_sexes[batch_idx] = sex.item()

        site_probs = site_prob.cpu().numpy()
        all_site_probs[batch_idx] = site_probs
        all_site_labels[batch_idx] = site.item()
        
        patient_results.update({slide_id: {'slide_id': np.array(slide_id), 'cls_prob': cls_probs, 'cls_label': label.item(), 
                                'site_prob': site_probs, 'site_label': site.item(),
                                'A': model_results_dict['A'],
                                'features': model_results_dict['features']
                                }})

    save_pkl(os.path.join(args.save_dir, 'result.pkl'), {'patient_results': patient_results})    
    print('Done')