# SSH Certificates

## Background

A typical ssh configuration involves two pairs of keys:

* A pair that the `sshd` daemon uses, namely, `/etc/ssh/ssh_host_rsa_key` (private) and `/etc/ssh/ssh_host_rsa_key.pub` (public)


A useful feature of OpenSSH authentication is the ability to use certs
instead of public keys in `authorized_keys` and `known_hosts`.

There are two kinds of certs:

* User certs, which typically go in the user's `.ssh/` directory and are presented to the ssh server. The server keeps the CA cert in
* Host certs, which typically go in the server's `/etc/ssh/` directory and are presented to the ssh client to authenticate the host. They end up in the user's `.ssh/authorized_hosts`


## CA Set-up

Start by setting up keys for the CA. I recommend having one key for signing user keys, and another for signing host keys:

    ssh-keygen -t rsa -b 2048 -N '' -C CA_for_host_keys -f ca_rsa_host
    ssh-keygen -t rsa -b 2048 -N '' -C CA_for_user_keys -f ca_rsa_user

These generated `ca_rsa_{host,user}{,.pub}`.  The private keys have no passphrase, so keep them safe!

Put the contents

## Keys with certs

SSH key management is easier when using ssh certificates, especially for service accounts. I have created an ssh CA key pair for signing _user_ keys; they are listed in Valentine.

To use, put the following line in the target account's `.ssh/authorized_keys`:

    cert-authority ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQDjg8pN+Y5bmQAWbruZf0222oVcKKpPcgpuydklV56YEjoJ1KHrIRj32YBqsWy05ySDi18cYfrXEqz/HBlsqbx7SVnmP1DcDPEt+33RztHwqJfBs3f2DHlkYrV20hRwqOuQ9jvppoJnBX6r89d0nZfC7F+C7lssyeNKQGz9rfFHo2T/Fe5McrJGkftKfOxnFHFyqlVoDqvlCsyL4MEgCPJb957HQkZl3lwLdmXh4VD3uAqVbtqZ4FsQjbiXAohR2wmub9z3VeKUb4t+SVmsb7TcW66o7C4E4FJlM51WVFLgkuy1xOHpR+fNZCuwDLPbqYemUC5IukYyzT3wE51Z3nAZ root@cavafy

This is the CA's public key, obviously.

To sign a user's public key:

    # ssh-keygen -s owal_ca_user_key -I 'JIs personal key' /home/ji/.ssh/id_rsa.pub

This will create `/home/ji/.ssh/id_rsa-cert.pub`, which `ssh` will now use. When using `ssh-agent`, clear it and reload the cert with `ssh-agent -d; ssh-add`

RTFM for how to revoke certs and how to maintain a CRL.

## Service keys

A "service key" is just another ssh key that does not belong to an individual, but is used by a service. Typically they will have no passphrase, so exercise caution with file permissions. Example:

    # ssh-keygen -t rsa -f piper_service_key -C 'piper'
    Generating public/private rsa key pair.
    Enter passphrase (empty for no passphrase):
    Enter same passphrase again:
    Your identification has been saved in piper_service_key.
    Your public key has been saved in piper_service_key.pub.
    The key fingerprint is:
    SHA256:ftKLBW+agdFz1j9KKpwZ/cquPhkOHDKBfmn1FsqEnNA piper
    The key's randomart image is:
    +---[RSA 2048]----+
    |  .= o           |
    |  . E o .        |
    | .   * o .       |
    |  . * +.o  .     |
    |   o +.oS.o .    |
    |      o+oB.  .   |
    |      .++**.. o  |
    |        O@ +.. . |
    |       .*=*..    |
    +----[SHA256]-----+
    root@cavafy:~# cat piper_service_key.pub
    ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQDfvTTc1qhsoXy9ott+V4U6u6iy64gNwRNDja1H5UOZMyVTWT/giAp/rkBf1BSUI9XOKF29P3hY3ZppfJMR+SPWAu65/AT/XM3to2H5jCFLQkG22MYuXFcj1cDiJhv0cgNQQCT8/UYi1ydnkRvl5UmdU3R3/n2Vn28W9Wo56aoQFM4CFptFLdxcd/6TySw+xRyuoPSw1TvIzbQFOrZ13bCDgy/RDFKLDP2ywKPCW6GM2dMDDUjFpSQVcV9ZFyq9edBoo7jQspoaXn9Naiu2Z17E3xgSX6nsIvRfLtXe3vN7fMfIkkQoaTLBsj9dEge1Blr19VZtqu4DyV/yLjQ6FLX5 piper
    root@cavafy:~# ssh-keygen -s owal_ca_user_key -I 'Piper service key' piper_service_key.pub
    Enter passphrase:
    Load key "owal_ca_user_key": incorrect passphrase supplied to decrypt private key
    root@cavafy:~# ssh-keygen -s owal_ca_user_key -I 'Piper service key' piper_service_key.pub
    Enter passphrase:
    Signed user key piper_service_key-cert.pub: id "Piper service key" serial 0 valid forever
    root@cavafy:~#

## Host keys.

Host keys are what ends up in your `known_hosts` file. Normally this gets populated when ssh prompts with "unknown fingerprint" and we blindly answer "yes" even though we have not checked the fingerprint. But for service accounts that ssh non-interactively, the file must be pre-populated, and it's best if it's pre-populated with a cert:

1. For each node that you want to enable cert-based authentication, copy its public host key locally: `scp gsu:/etc/ssh/ssh_host_rsa_key.pub .`
2. Create its cert: `ssh-keygen -s owal_ca_host_key -I 'gsu host key' -h ssh_host_rsa_key.pub`.
3. Copy the resulting cert back: `scp ssh_host_rsa_key-cert.pub gsu:`
4. Log on gsu:
  * move the cert file: `sudo mv ssh_host_rsa_key-cert.pub /etc/ssh/`
  * edit `/etc/default/ssh` to read `SSHD_OPTS='-c /etc/ssh/ssh_host_rsa_key-cert.pub'`
  * edit `/etc/ssh/sshd_confg` to remove non-rsa key directives
  * restart: `systemctl restart sshd.service`

2. The following line in an `authorized_keys` file will accept any host key signed by the CA:

    @cert-authority * ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQDh1AyvK57JANs46YStcKlyOcGeb7Nv6C8+RhXzGcGJ5xnm536VVGujw8kIm9foB8mWj+5A7DX/E1N4Jt4evbVafYsZCcvSI/1FysAw7KWF9EAjJn4CGBnyMzm37Hh56/s842AbQMq+v1RYDA6uBuRRs0fHtQgcjy1qt5TpSL7Qzwvq22ebka3b/RGQRCN0UIYR91q7qhK7nDp7ctOWWAY4bLiYjZbXpp0PxHS3dtKUW1TH+RdZqtV+IF2nLuBvKlA4mxoBK8QTGfUrznTRVOCvwxGE7x8Wy7kqKLOrcPKUVev83SUVDzIRVcbdxhVwcdJaglfLhY2y2W1NCEms1Oud owal_ca_host_key.pub


## How the CA keys were generated:

    # ssh-keygen -t rsa -f owal_ca_user_key
    Generating public/private rsa key pair.
    Enter passphrase (empty for no passphrase):
    Enter same passphrase again:
    Your identification has been saved in owal_ca_user_key.
    Your public key has been saved in owal_ca_user_key.pub.
    The key fingerprint is:
    SHA256:Rdy998qCwtJiB+Ui0ylb7H4WMtAu1qfZkFaECufRnPs root@cavafy
    The key's randomart image is:
    +---[RSA 2048]----+
    |     o o ... .   |
    |  . o = ... . .  |
    |   + + o  .    . |
    |    + o o.    . .|
    |     * BS      ..|
    |    * / E       .|
    |   . X & . . . . |
    |    . B O . . o  |
    |     o.* .   .   |
    +----[SHA256]-----+

(keys and passphrase are in Valentine)

    # cat owal_ca_user_key.pub
    ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQDjg8pN+Y5bmQAWbruZf0222oVcKKpPcgpuydklV56YEjoJ1KHrIRj32YBqsWy05ySDi18cYfrXEqz/HBlsqbx7SVnmP1DcDPEt+33RztHwqJfBs3f2DHlkYrV20hRwqOuQ9jvppoJnBX6r89d0nZfC7F+C7lssyeNKQGz9rfFHo2T/Fe5McrJGkftKfOxnFHFyqlVoDqvlCsyL4MEgCPJb957HQkZl3lwLdmXh4VD3uAqVbtqZ4FsQjbiXAohR2wmub9z3VeKUb4t+SVmsb7TcW66o7C4E4FJlM51WVFLgkuy1xOHpR+fNZCuwDLPbqYemUC5IukYyzT3wE51Z3nAZ root@cavafy
    # cat owal_ca_host_key.pub
    ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQDh1AyvK57JANs46YStcKlyOcGeb7Nv6C8+RhXzGcGJ5xnm536VVGujw8kIm9foB8mWj+5A7DX/E1N4Jt4evbVafYsZCcvSI/1FysAw7KWF9EAjJn4CGBnyMzm37Hh56/s842AbQMq+v1RYDA6uBuRRs0fHtQgcjy1qt5TpSL7Qzwvq22ebka3b/RGQRCN0UIYR91q7qhK7nDp7ctOWWAY4bLiYjZbXpp0PxHS3dtKUW1TH+RdZqtV+IF2nLuBvKlA4mxoBK8QTGfUrznTRVOCvwxGE7x8Wy7kqKLOrcPKUVev83SUVDzIRVcbdxhVwcdJaglfLhY2y2W1NCEms1Oud root@cavafy
