# ACM virtualization label overlay

Render an opt-in label for two managed clusters while preserving existing metadata and leaving a third cluster unchanged.

## What this proves

That an opt-in label can be added through GitOps without disturbing other clusters or metadata: the Kustomize overlay adds `acm/cnv-operator-install: "true"` to the `virt-east` and `virt-west` ManagedCluster fixtures, and `verify.py` checks the rendered result, including that the third cluster is unchanged.

```mermaid
flowchart TD
  A[Three synthetic objects] --> B[Kustomize overlay]
  B --> C[Review selected labels]
```

## Run the example

Install Kustomize 5 and Python 3 with PyYAML. Render locally. These partial ManagedCluster examples are fixtures only. Do not apply them. Review existing operator ownership before reusing the patches in an overlay that manages real objects. Targets must have an existing labels map.

```sh
kustomize build . | python3 verify.py
```

![Example run](example.png)

[Field guide](https://thomasphall.github.io/posts/acm-217-cross-cluster-vm-live-migration/) · [Thomas Hall](https://github.com/thomasphall)

Personal project. Linked articles and excerpts by Thomas Hall are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## License

Code in this repository is licensed under the [Apache License 2.0](LICENSE).
