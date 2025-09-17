export CUDA_VISIBLE_DEVICES=3

# data_root_dir=/jhcnas4/Pathology/Patches/Nanfang_Lung_Cohort2/pt_files/h-optimus-1
# ckpt_path=/jhcnas5/Pathology/NanfangHospital/code/UPLC/results/Nanfang_cohort1_w_age_h-optimus-1_s1/s_0_checkpoint.pt
# split_dir=/jhcnas5/jmabq/Pathology/NanfangHospital/code/splits/Nanfang_cohort2_100
# save_dir=/jhcnas5/Pathology/NanfangHospital/code/Visualization/cohort2_external_DeepPMD-hoptimus-1
# dim=1536

# n_classes=7

# nohup python external_eval.py \
#     --n_classes $n_classes \
#     --ckpt_path $ckpt_path \
#     --splits_dir $split_dir \
#     --split test \
#     --use_age \
#     --dim $dim \
#     --save_dir $save_dir \
#     --task Nanfang_cohort2  \
#     --results_dir results \
#     --data_root_dir $data_root_dir > "eval_nanfang_cohort2.log" 2>&1 &



# # WSI only
# data_root_dir=/jhcnas4/Pathology/Patches/Nanfang_Lung_Cohort2/pt_files/h-optimus-1
# ckpt_path=/jhcnas5/Pathology/NanfangHospital/code/UPLC/results/nanfang_cohort1_wsi_only_h-optimus-1_s1/s_0_checkpoint.pt
# split_dir=/jhcnas5/jmabq/Pathology/NanfangHospital/code/splits/Nanfang_cohort2_100
# save_dir=/jhcnas5/Pathology/NanfangHospital/code/Visualization/cohort2_external_DeepPMD-hoptimus-1_WSI_ONLY
# dim=1536

# n_classes=7

# nohup python external_eval.py \
#     --n_classes $n_classes \
#     --ckpt_path $ckpt_path \
#     --splits_dir $split_dir \
#     --split test \
#     --dim $dim \
#     --save_dir $save_dir \
#     --task Nanfang_cohort2  \
#     --results_dir results \
#     --data_root_dir $data_root_dir > "eval_nanfang_cohort2_WSI_only.log" 2>&1 &


# # WSI + age
# data_root_dir=/jhcnas4/Pathology/Patches/Nanfang_Lung_Cohort2/pt_files/h-optimus-1
# ckpt_path=/jhcnas5/Pathology/NanfangHospital/code/UPLC/results/nanfang_cohort1_wsi_age_no_sex_h-optimus-1_s1/s_0_checkpoint.pt
# split_dir=/jhcnas5/jmabq/Pathology/NanfangHospital/code/splits/Nanfang_cohort2_100
# save_dir=/jhcnas5/Pathology/NanfangHospital/code/Visualization/cohort2_external_DeepPMD-hoptimus-1_WSI_AGE
# dim=1536

# n_classes=7

# nohup python external_eval.py \
#     --n_classes $n_classes \
#     --ckpt_path $ckpt_path \
#     --splits_dir $split_dir \
#     --split test \
#     --dim $dim \
#     --use_age \
#     --save_dir $save_dir \
#     --task Nanfang_cohort2  \
#     --results_dir results \
#     --data_root_dir $data_root_dir > "eval_nanfang_cohort2_wsi_age.log" 2>&1 &

# WSI + sex
data_root_dir=/jhcnas4/Pathology/Patches/Nanfang_Lung_Cohort2/pt_files/h-optimus-1
ckpt_path=/jhcnas5/Pathology/NanfangHospital/code/UPLC/results/Nanfang_cohort1_wo_age_h-optimus-1_s1/s_0_checkpoint.pt
split_dir=/jhcnas5/jmabq/Pathology/NanfangHospital/code/splits/Nanfang_cohort2_100
save_dir=/jhcnas5/Pathology/NanfangHospital/code/Visualization/cohort2_external_DeepPMD-hoptimus-1_WSI_SEX
dim=1536

n_classes=7

nohup python external_eval.py \
    --n_classes $n_classes \
    --ckpt_path $ckpt_path \
    --splits_dir $split_dir \
    --split test \
    --dim $dim \
    --use_sex \
    --save_dir $save_dir \
    --task Nanfang_cohort2  \
    --results_dir results \
    --data_root_dir $data_root_dir > "eval_nanfang_cohort2_wsi_sex.log" 2>&1 &