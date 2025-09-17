export CUDA_VISIBLE_DEVICES=1


data_root_dir=/jhcnas4/Pathology/Patches/Nanfang_Lung_Cohort1/pt_files/h-optimus-1
split_dir=/jhcnas5/jmabq/Pathology/NanfangHospital/code/splits/Nanfang_cohort1_100
n_classes=7
dim=1536

# age + sex + WSI
# nohup python main_mtl_concat.py \
#     --drop_out \
#     --early_stopping \
#     --lr 2e-4 \
#     --k 1 \
#     --n_classes $n_classes \
#     --split_dir $split_dir \
#     --use_age \
#     --use_sex \
#     --dim $dim \
#     --exp_code Nanfang_cohort1_w_age_h-optimus-1  \
#     --task Nanfang_cohort1  \
#     --data_root_dir $data_root_dir > "nanfang_cohort1_w_age.log" 2>&1 &


# sex + WSI
# nohup python main_mtl_concat.py \
#     --drop_out \
#     --early_stopping \
#     --lr 2e-4 \
#     --k 1 \
#     --n_classes $n_classes \
#     --split_dir $split_dir \
#     --use_sex \
#     --dim $dim \
#     --exp_code Nanfang_cohort1_wo_age_h-optimus-1  \
#     --task Nanfang_cohort1  \
#     --data_root_dir $data_root_dir > "nanfang_cohort1_wo_age.log" 2>&1 &


# age + WSI
nohup python main_mtl_concat.py \
    --drop_out \
    --early_stopping \
    --lr 2e-4 \
    --k 1 \
    --n_classes $n_classes \
    --split_dir $split_dir \
    --use_age \
    --dim $dim \
    --exp_code nanfang_cohort1_wsi_age_no_sex_h-optimus-1  \
    --task Nanfang_cohort1  \
    --data_root_dir $data_root_dir > "nanfang_cohort1_wsi_age_no_sex.log" 2>&1 &


#  WSI only
nohup python main_mtl_concat.py \
    --drop_out \
    --early_stopping \
    --lr 2e-4 \
    --k 1 \
    --n_classes $n_classes \
    --split_dir $split_dir \
    --dim $dim \
    --exp_code nanfang_cohort1_wsi_only_h-optimus-1  \
    --task Nanfang_cohort1  \
    --data_root_dir $data_root_dir > "nanfang_cohort1_wsi_only.log" 2>&1 &