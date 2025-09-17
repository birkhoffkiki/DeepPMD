<!-- # GPFM
## DeepPMD: Primary-Metastatic Classification and Origin Prediction in LUAD -->
![header](https://capsule-render.vercel.app/api?type=waving&height=200&color=gradient&text=DeepPMD&fontSize=40&animation=twinkling&desc=Primary-Metastatic%20Classification%20and%20Origin%20Prediction%20in%20LUAD&fontAlign=18&descAlign=49&descSize=25&fontAlignY=24)
<!-- [![Arxiv Page](https://img.shields.io/badge/Arxiv-2407.18449-red?style=flat-square)](https://arxiv.org/abs/2407.18449) -->
![GitHub last commit](https://img.shields.io/github/last-commit/birkhoffkiki/GPFM?style=flat-square)
<!-- [![Hugging face](https://img.shields.io/badge/%F0%9F%A4%97%20%20-GPFM-yellow)](https://huggingface.co/majiabo/GPFM) -->
[![X (formerly Twitter) Follow](https://img.shields.io/twitter/follow/SMARTLab_HKUST%20)](https://x.com/SMARTLab_HKUST)
--- 
<!-- ✨Journal Link [https://www.nature.com/articles/s41551-025-01488-4](https://www.nature.com/articles/s41551-025-01488-4)   -->
<!-- ✨ We release [PathBench](https://birkhoffkiki.github.io/PathBench/) (May 2025), A **Multi-task, Multi-organ Benchmark** for Real-world Clinical Performance Evaluation of Pathology Foundation Models   -->
<!-- ✨ **Exciting News! (April 2025)** Our paper **GPFM** has been accepted by NBME! 🎉   -->

<!-- - We released [PrePATH](https://github.com/birkhoffkiki/PrePATH). It supports more models, we recommend using it to extract features. -->
<!-- - See our multimodal knowledge enhanced foundation model [mSTAR](https://github.com/Innse/mSTAR), it performs better on some tasks. -->


The official implementation of **DeepPMD**. 
This project is based on the following great projects:
* [TOAD](https://github.com/mahmoodlab/TOAD)  
* [PrePAHT](https://github.com/birkhoffkiki/PrePATH/tree/main)  
see others works of HKUST [SmartLab](https://hkustsmartlab.github.io/) 
![main_figure](docs/main_figure.png) 



## 🚀 Install
```bash
git clone https://github.com/birkhoffkiki/DeepPMD.git
cd DeepPMD
pip install -r requirements.txt
```

## Prepare dataset
We provide a sample dataset csv in dataset_csv, you need to construct your data like that csv, then add the dataset in `dataset\__init__.py`.  
If one case contains more than one slides, use `;` to concat the slides. For example,  
`dir,case_id,slide_id,label,sex,age,site`  
`/feature/root/path,PA1603510,1012853;1012854;1012855;1012856,breast,female,51,Metastatic`  

## Extract features
You can use [PrePATH](https://github.com/birkhoffkiki/PrePATH/tree/main) to extract features.

## Train your model
```bash
cd root_dir_of_project
bash train.sh
```
