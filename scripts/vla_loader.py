import torch
from transformers import AutoModelForVision2Seq, AutoProcessor
from transformers import BitsAndBytesConfig

def load_vla_model(model_id="openvla/openvla-7b", quantization="4bit"):
    """
    Loads a VLA model with optional quantization for consumer GPUs.
    """
    print(f"Loading {model_id} with {quantization} quantization...")
    
    bnb_config = None
    if quantization == "4bit":
        bnb_config = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_compute_dtype=torch.bfloat16
        )
    elif quantization == "8bit":
        bnb_config = BitsAndBytesConfig(load_in_8bit=True)

    model = AutoModelForVision2Seq.from_pretrained(
        model_id,
        quantization_config=bnb_config,
        device_map="auto",
        trust_remote_code=True
    )
    
    processor = AutoProcessor.from_pretrained(model_id, trust_remote_code=True)
    
    return model, processor

if __name__ == "__main__":
    # Test loading (requires model weights)
    # model, processor = load_vla_model()
    pass
