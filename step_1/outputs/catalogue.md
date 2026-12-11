# Catalogue des points d'observation

Généré par `uv run step_1/catalogue.py`. Ne pas modifier à la main.

Modèle : `LiquidAI/d1-omni-600M`, révision `02b55d7076f15129e59ab3f94783f32c4b088674`.

L est la longueur de la séquence en tokens. La première dimension de taille 1 est la dimension de lot (une seule séquence par passe forward). « Perturbé via » indique où la vérification des gradients applique sa perturbation, quand ce n'est pas au point lui-même. C'est le cas des états du flux résiduel, qui ne sont la sortie d'aucun module.

## Points lus (145)

| Point | Lu en | Forme | Perturbé via |
|---|---|---|---|
| `embed` | sortie de `encoder.embed_tokens` | (L, 1024) | — |
| `trunk.0.resid_pre` | entrée de `encoder.layers.0.operator_norm` | (1, L, 1024) | sortie de `encoder.embed_tokens` |
| `trunk.0.conv.bcx` | sortie de `encoder.layers.0.conv.in_proj` | (1, L, 3072) | — |
| `trunk.0.conv.out_pre` | entrée de `encoder.layers.0.conv.out_proj` | (1, L, 1024) | — |
| `trunk.0.mixer_out` | sortie de `encoder.layers.0.conv` | (1, L, 1024) | — |
| `trunk.0.resid_mid` | entrée de `encoder.layers.0.ffn_norm` | (1, L, 1024) | sortie de `encoder.layers.0.conv` |
| `trunk.0.mlp.hidden` | entrée de `encoder.layers.0.feed_forward.w2` | (1, L, 4608) | — |
| `trunk.0.mlp_out` | sortie de `encoder.layers.0.feed_forward` | (1, L, 1024) | — |
| `trunk.1.resid_pre` | entrée de `encoder.layers.1.operator_norm` | (1, L, 1024) | sortie de `encoder.layers.0.feed_forward` |
| `trunk.1.conv.bcx` | sortie de `encoder.layers.1.conv.in_proj` | (1, L, 3072) | — |
| `trunk.1.conv.out_pre` | entrée de `encoder.layers.1.conv.out_proj` | (1, L, 1024) | — |
| `trunk.1.mixer_out` | sortie de `encoder.layers.1.conv` | (1, L, 1024) | — |
| `trunk.1.resid_mid` | entrée de `encoder.layers.1.ffn_norm` | (1, L, 1024) | sortie de `encoder.layers.1.conv` |
| `trunk.1.mlp.hidden` | entrée de `encoder.layers.1.feed_forward.w2` | (1, L, 4608) | — |
| `trunk.1.mlp_out` | sortie de `encoder.layers.1.feed_forward` | (1, L, 1024) | — |
| `trunk.2.resid_pre` | entrée de `encoder.layers.2.operator_norm` | (1, L, 1024) | sortie de `encoder.layers.1.feed_forward` |
| `trunk.2.attn.q` | sortie de `encoder.layers.2.self_attn.q_layernorm` | (1, L, 16, 64) | — |
| `trunk.2.attn.k` | sortie de `encoder.layers.2.self_attn.k_layernorm` | (1, L, 8, 64) | — |
| `trunk.2.attn.v` | sortie de `encoder.layers.2.self_attn.v_proj` | (1, L, 512) | — |
| `trunk.2.attn.z` | entrée de `encoder.layers.2.self_attn.out_proj` | (1, L, 1024) | — |
| `trunk.2.mixer_out` | sortie de `encoder.layers.2.self_attn` | (1, L, 1024) | — |
| `trunk.2.resid_mid` | entrée de `encoder.layers.2.ffn_norm` | (1, L, 1024) | sortie de `encoder.layers.2.self_attn` |
| `trunk.2.mlp.hidden` | entrée de `encoder.layers.2.feed_forward.w2` | (1, L, 4608) | — |
| `trunk.2.mlp_out` | sortie de `encoder.layers.2.feed_forward` | (1, L, 1024) | — |
| `trunk.3.resid_pre` | entrée de `encoder.layers.3.operator_norm` | (1, L, 1024) | sortie de `encoder.layers.2.feed_forward` |
| `trunk.3.conv.bcx` | sortie de `encoder.layers.3.conv.in_proj` | (1, L, 3072) | — |
| `trunk.3.conv.out_pre` | entrée de `encoder.layers.3.conv.out_proj` | (1, L, 1024) | — |
| `trunk.3.mixer_out` | sortie de `encoder.layers.3.conv` | (1, L, 1024) | — |
| `trunk.3.resid_mid` | entrée de `encoder.layers.3.ffn_norm` | (1, L, 1024) | sortie de `encoder.layers.3.conv` |
| `trunk.3.mlp.hidden` | entrée de `encoder.layers.3.feed_forward.w2` | (1, L, 4608) | — |
| `trunk.3.mlp_out` | sortie de `encoder.layers.3.feed_forward` | (1, L, 1024) | — |
| `trunk.4.resid_pre` | entrée de `encoder.layers.4.operator_norm` | (1, L, 1024) | sortie de `encoder.layers.3.feed_forward` |
| `trunk.4.conv.bcx` | sortie de `encoder.layers.4.conv.in_proj` | (1, L, 3072) | — |
| `trunk.4.conv.out_pre` | entrée de `encoder.layers.4.conv.out_proj` | (1, L, 1024) | — |
| `trunk.4.mixer_out` | sortie de `encoder.layers.4.conv` | (1, L, 1024) | — |
| `trunk.4.resid_mid` | entrée de `encoder.layers.4.ffn_norm` | (1, L, 1024) | sortie de `encoder.layers.4.conv` |
| `trunk.4.mlp.hidden` | entrée de `encoder.layers.4.feed_forward.w2` | (1, L, 4608) | — |
| `trunk.4.mlp_out` | sortie de `encoder.layers.4.feed_forward` | (1, L, 1024) | — |
| `trunk.5.resid_pre` | entrée de `encoder.layers.5.operator_norm` | (1, L, 1024) | sortie de `encoder.layers.4.feed_forward` |
| `trunk.5.attn.q` | sortie de `encoder.layers.5.self_attn.q_layernorm` | (1, L, 16, 64) | — |
| `trunk.5.attn.k` | sortie de `encoder.layers.5.self_attn.k_layernorm` | (1, L, 8, 64) | — |
| `trunk.5.attn.v` | sortie de `encoder.layers.5.self_attn.v_proj` | (1, L, 512) | — |
| `trunk.5.attn.z` | entrée de `encoder.layers.5.self_attn.out_proj` | (1, L, 1024) | — |
| `trunk.5.mixer_out` | sortie de `encoder.layers.5.self_attn` | (1, L, 1024) | — |
| `trunk.5.resid_mid` | entrée de `encoder.layers.5.ffn_norm` | (1, L, 1024) | sortie de `encoder.layers.5.self_attn` |
| `trunk.5.mlp.hidden` | entrée de `encoder.layers.5.feed_forward.w2` | (1, L, 4608) | — |
| `trunk.5.mlp_out` | sortie de `encoder.layers.5.feed_forward` | (1, L, 1024) | — |
| `trunk.6.resid_pre` | entrée de `encoder.layers.6.operator_norm` | (1, L, 1024) | sortie de `encoder.layers.5.feed_forward` |
| `trunk.6.conv.bcx` | sortie de `encoder.layers.6.conv.in_proj` | (1, L, 3072) | — |
| `trunk.6.conv.out_pre` | entrée de `encoder.layers.6.conv.out_proj` | (1, L, 1024) | — |
| `trunk.6.mixer_out` | sortie de `encoder.layers.6.conv` | (1, L, 1024) | — |
| `trunk.6.resid_mid` | entrée de `encoder.layers.6.ffn_norm` | (1, L, 1024) | sortie de `encoder.layers.6.conv` |
| `trunk.6.mlp.hidden` | entrée de `encoder.layers.6.feed_forward.w2` | (1, L, 4608) | — |
| `trunk.6.mlp_out` | sortie de `encoder.layers.6.feed_forward` | (1, L, 1024) | — |
| `trunk.7.resid_pre` | entrée de `encoder.layers.7.operator_norm` | (1, L, 1024) | sortie de `encoder.layers.6.feed_forward` |
| `trunk.7.conv.bcx` | sortie de `encoder.layers.7.conv.in_proj` | (1, L, 3072) | — |
| `trunk.7.conv.out_pre` | entrée de `encoder.layers.7.conv.out_proj` | (1, L, 1024) | — |
| `trunk.7.mixer_out` | sortie de `encoder.layers.7.conv` | (1, L, 1024) | — |
| `trunk.7.resid_mid` | entrée de `encoder.layers.7.ffn_norm` | (1, L, 1024) | sortie de `encoder.layers.7.conv` |
| `trunk.7.mlp.hidden` | entrée de `encoder.layers.7.feed_forward.w2` | (1, L, 4608) | — |
| `trunk.7.mlp_out` | sortie de `encoder.layers.7.feed_forward` | (1, L, 1024) | — |
| `trunk.8.resid_pre` | entrée de `encoder.layers.8.operator_norm` | (1, L, 1024) | sortie de `encoder.layers.7.feed_forward` |
| `trunk.8.attn.q` | sortie de `encoder.layers.8.self_attn.q_layernorm` | (1, L, 16, 64) | — |
| `trunk.8.attn.k` | sortie de `encoder.layers.8.self_attn.k_layernorm` | (1, L, 8, 64) | — |
| `trunk.8.attn.v` | sortie de `encoder.layers.8.self_attn.v_proj` | (1, L, 512) | — |
| `trunk.8.attn.z` | entrée de `encoder.layers.8.self_attn.out_proj` | (1, L, 1024) | — |
| `trunk.8.mixer_out` | sortie de `encoder.layers.8.self_attn` | (1, L, 1024) | — |
| `trunk.8.resid_mid` | entrée de `encoder.layers.8.ffn_norm` | (1, L, 1024) | sortie de `encoder.layers.8.self_attn` |
| `trunk.8.mlp.hidden` | entrée de `encoder.layers.8.feed_forward.w2` | (1, L, 4608) | — |
| `trunk.8.mlp_out` | sortie de `encoder.layers.8.feed_forward` | (1, L, 1024) | — |
| `trunk.9.resid_pre` | entrée de `encoder.layers.9.operator_norm` | (1, L, 1024) | sortie de `encoder.layers.8.feed_forward` |
| `trunk.9.conv.bcx` | sortie de `encoder.layers.9.conv.in_proj` | (1, L, 3072) | — |
| `trunk.9.conv.out_pre` | entrée de `encoder.layers.9.conv.out_proj` | (1, L, 1024) | — |
| `trunk.9.mixer_out` | sortie de `encoder.layers.9.conv` | (1, L, 1024) | — |
| `trunk.9.resid_mid` | entrée de `encoder.layers.9.ffn_norm` | (1, L, 1024) | sortie de `encoder.layers.9.conv` |
| `trunk.9.mlp.hidden` | entrée de `encoder.layers.9.feed_forward.w2` | (1, L, 4608) | — |
| `trunk.9.mlp_out` | sortie de `encoder.layers.9.feed_forward` | (1, L, 1024) | — |
| `trunk.10.resid_pre` | entrée de `encoder.layers.10.operator_norm` | (1, L, 1024) | sortie de `encoder.layers.9.feed_forward` |
| `trunk.10.attn.q` | sortie de `encoder.layers.10.self_attn.q_layernorm` | (1, L, 16, 64) | — |
| `trunk.10.attn.k` | sortie de `encoder.layers.10.self_attn.k_layernorm` | (1, L, 8, 64) | — |
| `trunk.10.attn.v` | sortie de `encoder.layers.10.self_attn.v_proj` | (1, L, 512) | — |
| `trunk.10.attn.z` | entrée de `encoder.layers.10.self_attn.out_proj` | (1, L, 1024) | — |
| `trunk.10.mixer_out` | sortie de `encoder.layers.10.self_attn` | (1, L, 1024) | — |
| `trunk.10.resid_mid` | entrée de `encoder.layers.10.ffn_norm` | (1, L, 1024) | sortie de `encoder.layers.10.self_attn` |
| `trunk.10.mlp.hidden` | entrée de `encoder.layers.10.feed_forward.w2` | (1, L, 4608) | — |
| `trunk.10.mlp_out` | sortie de `encoder.layers.10.feed_forward` | (1, L, 1024) | — |
| `trunk.11.resid_pre` | entrée de `encoder.layers.11.operator_norm` | (1, L, 1024) | sortie de `encoder.layers.10.feed_forward` |
| `trunk.11.conv.bcx` | sortie de `encoder.layers.11.conv.in_proj` | (1, L, 3072) | — |
| `trunk.11.conv.out_pre` | entrée de `encoder.layers.11.conv.out_proj` | (1, L, 1024) | — |
| `trunk.11.mixer_out` | sortie de `encoder.layers.11.conv` | (1, L, 1024) | — |
| `trunk.11.resid_mid` | entrée de `encoder.layers.11.ffn_norm` | (1, L, 1024) | sortie de `encoder.layers.11.conv` |
| `trunk.11.mlp.hidden` | entrée de `encoder.layers.11.feed_forward.w2` | (1, L, 4608) | — |
| `trunk.11.mlp_out` | sortie de `encoder.layers.11.feed_forward` | (1, L, 1024) | — |
| `trunk.12.resid_pre` | entrée de `encoder.layers.12.operator_norm` | (1, L, 1024) | sortie de `encoder.layers.11.feed_forward` |
| `trunk.12.attn.q` | sortie de `encoder.layers.12.self_attn.q_layernorm` | (1, L, 16, 64) | — |
| `trunk.12.attn.k` | sortie de `encoder.layers.12.self_attn.k_layernorm` | (1, L, 8, 64) | — |
| `trunk.12.attn.v` | sortie de `encoder.layers.12.self_attn.v_proj` | (1, L, 512) | — |
| `trunk.12.attn.z` | entrée de `encoder.layers.12.self_attn.out_proj` | (1, L, 1024) | — |
| `trunk.12.mixer_out` | sortie de `encoder.layers.12.self_attn` | (1, L, 1024) | — |
| `trunk.12.resid_mid` | entrée de `encoder.layers.12.ffn_norm` | (1, L, 1024) | sortie de `encoder.layers.12.self_attn` |
| `trunk.12.mlp.hidden` | entrée de `encoder.layers.12.feed_forward.w2` | (1, L, 4608) | — |
| `trunk.12.mlp_out` | sortie de `encoder.layers.12.feed_forward` | (1, L, 1024) | — |
| `trunk.13.resid_pre` | entrée de `encoder.layers.13.operator_norm` | (1, L, 1024) | sortie de `encoder.layers.12.feed_forward` |
| `trunk.13.conv.bcx` | sortie de `encoder.layers.13.conv.in_proj` | (1, L, 3072) | — |
| `trunk.13.conv.out_pre` | entrée de `encoder.layers.13.conv.out_proj` | (1, L, 1024) | — |
| `trunk.13.mixer_out` | sortie de `encoder.layers.13.conv` | (1, L, 1024) | — |
| `trunk.13.resid_mid` | entrée de `encoder.layers.13.ffn_norm` | (1, L, 1024) | sortie de `encoder.layers.13.conv` |
| `trunk.13.mlp.hidden` | entrée de `encoder.layers.13.feed_forward.w2` | (1, L, 4608) | — |
| `trunk.13.mlp_out` | sortie de `encoder.layers.13.feed_forward` | (1, L, 1024) | — |
| `trunk.14.resid_pre` | entrée de `encoder.layers.14.operator_norm` | (1, L, 1024) | sortie de `encoder.layers.13.feed_forward` |
| `trunk.14.attn.q` | sortie de `encoder.layers.14.self_attn.q_layernorm` | (1, L, 16, 64) | — |
| `trunk.14.attn.k` | sortie de `encoder.layers.14.self_attn.k_layernorm` | (1, L, 8, 64) | — |
| `trunk.14.attn.v` | sortie de `encoder.layers.14.self_attn.v_proj` | (1, L, 512) | — |
| `trunk.14.attn.z` | entrée de `encoder.layers.14.self_attn.out_proj` | (1, L, 1024) | — |
| `trunk.14.mixer_out` | sortie de `encoder.layers.14.self_attn` | (1, L, 1024) | — |
| `trunk.14.resid_mid` | entrée de `encoder.layers.14.ffn_norm` | (1, L, 1024) | sortie de `encoder.layers.14.self_attn` |
| `trunk.14.mlp.hidden` | entrée de `encoder.layers.14.feed_forward.w2` | (1, L, 4608) | — |
| `trunk.14.mlp_out` | sortie de `encoder.layers.14.feed_forward` | (1, L, 1024) | — |
| `trunk.15.resid_pre` | entrée de `encoder.layers.15.operator_norm` | (1, L, 1024) | sortie de `encoder.layers.14.feed_forward` |
| `trunk.15.conv.bcx` | sortie de `encoder.layers.15.conv.in_proj` | (1, L, 3072) | — |
| `trunk.15.conv.out_pre` | entrée de `encoder.layers.15.conv.out_proj` | (1, L, 1024) | — |
| `trunk.15.mixer_out` | sortie de `encoder.layers.15.conv` | (1, L, 1024) | — |
| `trunk.15.resid_mid` | entrée de `encoder.layers.15.ffn_norm` | (1, L, 1024) | sortie de `encoder.layers.15.conv` |
| `trunk.15.mlp.hidden` | entrée de `encoder.layers.15.feed_forward.w2` | (1, L, 4608) | — |
| `trunk.15.mlp_out` | sortie de `encoder.layers.15.feed_forward` | (1, L, 1024) | — |
| `trunk.final_pre` | entrée de `encoder.embedding_norm` | (1, L, 1024) | sortie de `encoder.layers.15.feed_forward` |
| `trunk.final` | sortie de `encoder.embedding_norm` | (1, L, 1024) | — |
| `head.type_emb` | sortie de `head.type_emb` | (1, 1024) | — |
| `head.0.resid_pre` | entrée de `head.head.layers.0` | (1, L, 1024) | — |
| `head.0.attn_in` | sortie de `head.head.layers.0.norm1` | (1, L, 1024) | — |
| `head.0.attn_out` | sortie de `head.head.layers.0.self_attn` | (1, L, 1024) | — |
| `head.0.resid_mid` | entrée de `head.head.layers.0.norm2` | (1, L, 1024) | sortie de `head.head.layers.0.self_attn` |
| `head.0.mlp.hidden` | entrée de `head.head.layers.0.linear2` | (1, L, 4096) | — |
| `head.0.mlp_out` | sortie de `head.head.layers.0.linear2` | (1, L, 1024) | — |
| `head.0.resid_post` | sortie de `head.head.layers.0` | (1, L, 1024) | — |
| `head.1.resid_pre` | entrée de `head.head.layers.1` | (1, L, 1024) | — |
| `head.1.attn_in` | sortie de `head.head.layers.1.norm1` | (1, L, 1024) | — |
| `head.1.attn_out` | sortie de `head.head.layers.1.self_attn` | (1, L, 1024) | — |
| `head.1.resid_mid` | entrée de `head.head.layers.1.norm2` | (1, L, 1024) | sortie de `head.head.layers.1.self_attn` |
| `head.1.mlp.hidden` | entrée de `head.head.layers.1.linear2` | (1, L, 4096) | — |
| `head.1.mlp_out` | sortie de `head.head.layers.1.linear2` | (1, L, 1024) | — |
| `head.1.resid_post` | sortie de `head.head.layers.1` | (1, L, 1024) | — |
| `head.markers` | entrée de `head.scorer` | (1, 2, 1024) | — |
| `head.scorer.hidden` | entrée de `head.scorer.3` | (1, 2, 1024) | — |
| `head.logits` | sortie de `head.scorer` | (1, 2, 1) | — |

## Grandeurs recalculées (10)

| Grandeur | Couches | Forme | Calculée à partir de |
|---|---|---|---|
| `trunk.{i}.attn.pattern` | 2, 5, 8, 10, 12, 14 | (1, 16, L, L) | trunk.{i}.attn.q, trunk.{i}.attn.k (+ RoPE du modèle) |
| `head.{j}.attn.pattern` | 0, 1 | (1, 16, L, L) | head.{j}.attn_in (+ poids in_proj de MultiheadAttention) |
| `head.{j}.attn.z` | 0, 1 | (1, L, 1024) | head.{j}.attn.pattern, head.{j}.attn_in (+ poids in_proj) |
