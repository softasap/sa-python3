import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_python3_version(host):
    out = host.run("python3 --version")

    assert out.rc == 0
    # mirrors defaults/main.yml python_version
    assert '3.15.3' in out.stdout


def test_source_built_binary(host):
    f = host.file('/usr/local/bin/python3')

    assert f.exists
    out = host.run("/usr/local/bin/python3 -c "
                   "\"import sys; print('%d.%d.%d' % sys.version_info[:3])\"")

    assert out.rc == 0
    assert out.stdout.strip() == '3.15.3'


# NOTE: testinfra tests run via `pytest` against the molecule inventory.
# They require the paramiko package (in pyproject.toml) and resolvable
# SSH targets — prefer the ansible verifier (verify.yml) which runs
# inside the molecule inventory context.
