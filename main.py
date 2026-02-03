import torch
def main():
    
    print("Torch version:", torch.__version__)
    print("CUDA available:", torch.cuda.is_available())


if __name__ == "__main__":
    main()
