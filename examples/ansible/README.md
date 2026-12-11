# Ansible: list regions

Install the [OCI Ansible collection](https://github.com/oracle/oci-ansible-collection) and its Python SDK dependency in an isolated environment. Configure an authorized OCI profile locally.

```bash
python -m pip install oci
ansible-galaxy collection install oracle.oci
ansible-playbook regions.yml
```

This example reads service metadata; it does not provision resources.
