#!/usr/bin/env python3
"""Template: supervised LoRA fine-tuning of a local/approved causal language model.

Not executed by the handbook build: transformers/peft and a licensed model
checkpoint are deployment-specific optional dependencies.
"""
from __future__ import annotations
import argparse
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True, help="Local path or approved Hugging Face model id")
    ap.add_argument("--text-file", type=Path, required=True, help="One training text example per line")
    ap.add_argument("--output", type=Path, default=Path("outputs/lora-adapter"))
    ap.add_argument("--target-modules", default="q_proj,v_proj", help="Inspect model modules; defaults are architecture-specific")
    args = ap.parse_args()
    try:
        from transformers import AutoModelForCausalLM, AutoTokenizer, Trainer, TrainingArguments, DataCollatorForLanguageModeling
        from peft import LoraConfig, TaskType, get_peft_model
        from torch.utils.data import Dataset
    except ImportError as exc:
        raise SystemExit("Install compatible transformers, peft and accelerate first: " + str(exc))

    if not args.text_file.is_file():
        raise SystemExit(f"Training text file not found: {args.text_file}")
    tokenizer = AutoTokenizer.from_pretrained(args.model)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    model = AutoModelForCausalLM.from_pretrained(args.model)
    targets = [name.strip() for name in args.target_modules.split(",") if name.strip()]
    module_names = {name for name, _ in model.named_modules()}
    missing = [name for name in targets if not any(m.endswith(name) for m in module_names)]
    if missing:
        raise SystemExit(f"Target modules not found: {missing}. Inspect model.named_modules() and set --target-modules.")

    class TextDataset(Dataset):
        def __init__(self, path):
            lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
            if not lines: raise ValueError("text file has no non-empty lines")
            self.items = tokenizer(lines, truncation=True, max_length=512)
        def __len__(self): return len(self.items["input_ids"])
        def __getitem__(self, i): return {k: v[i] for k, v in self.items.items()}

    config = LoraConfig(
        task_type=TaskType.CAUSAL_LM, r=8, lora_alpha=16, lora_dropout=0.05,
        target_modules=targets, bias="none",
    )
    model = get_peft_model(model, config)
    model.print_trainable_parameters()
    dataset = TextDataset(args.text_file)
    training_args = TrainingArguments(
        output_dir=str(args.output), num_train_epochs=1, per_device_train_batch_size=1,
        gradient_accumulation_steps=8, learning_rate=2e-4, logging_steps=10,
        save_strategy="epoch", report_to="none", fp16=False, bf16=False,
    )
    trainer = Trainer(
        model=model, args=training_args, train_dataset=dataset,
        data_collator=DataCollatorForLanguageModeling(tokenizer=tokenizer, mlm=False),
    )
    trainer.train()
    model.save_pretrained(args.output)
    tokenizer.save_pretrained(args.output)
    print(f"adapter saved to {args.output}")
    return 0


if __name__ == "__main__":
    main()
