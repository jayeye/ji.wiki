Small-footprint devices such as an Intel NUC are attractive to use as
residential gateways ("home routers"), but are hindered by their lack of
multiple Ethernet interfaces. I have found USB-attached interfaces to be
hideously unreliable, and that's not what you want in a machine that should stay up without adult supervision.

The solution is to use a managed switch, such as the Netgear GS105E or GS108E
(they are both around $40), or any switch which supports multiple VLANs.  One
port wil be marked as *Tagged*, and that will be the connected to the NUC; the
rest of the ports will be groups of *Untagged* ports.

Using the GS108E as an example; the number of ports in each group will vary
depending on your setup. If the port assignments look strange, it is because I'm
recycling an existing configuration where they make more sense. In particular,
you will probably want to use only one port for trunking, one for the cable
modem, and the remaining six for your internal network.

1. From the VLAN menu, enable 802.1q vlans and select the advanced configuration.

2. Select **Port PVID** and edit the settings to reflect the desired port-based VLAN ID:
[[png/portpvid.png]]

3. Select **VLAN Configuration** and set things to conform to step 2, and also put port 1 in all VLANs:
 [[png/vlanconfiguration.png]]

4. Select **VLAN Membership** and mark the ports for each VLAN. In this example, ports 3 and 4 are Untagged members of VLAN 3, ports 5-8 are Untagged members of VLAN 5.
 [[png/vlan1membership.png]]
 [[png/vlan3membership.png]]
 [[png/vlan5membership.png]]

## Using `systemd-networkd`



## Using `ifupdown`

Back on the NUC, running Ubuntu Server 16.04 LTS

    sudo su -l
    apt install vlan
    echo 8021q >> /etc/modules

then edit `/etc/network/interfaces` to look vaguely like this:

    # This file describes the network interfaces available on your system
    # and how to activate them. For more information, see interfaces(5).

    source /etc/network/interfaces.d/*

    # The loopback network interface
    auto lo
    iface lo inet loopback
      up ip route add blackhole 169.254.169.254

    # The primary network interface
    # Connect this to the trunking port of the switch and give it
    # a static address that will allow it to connect to the switch.
    # Netgear managed switches default to 192.168.0.239 after a minute
    # of not finding a DHCP server.
    auto eno1
    iface eno1 inet static
      address 192.168.0.42
      netmask 255.255.255.0
      up vconfig add eno1 3  # this connects to the internal network
      up vconfig add eno1 5  # this connects to the cable modem
      down vconfig rem eno1.3
      down vconfig rem eno1.5

    auto eno1.3
    iface eno1.3 inet static
      address 192.168.133.1
      netmask 255.255.255.0

    auto eno1.5
    iface eno1.5 inet dhcp
      up iptables -A INPUT -i eno1.5 -m state --state RELATED,ESTABLISHED -j ACCEPT
      up iptables -A INPUT -i eno1.5 -p tcp --dport 22                    -j ACCEPT
      up iptables -A INPUT -i eno1.5 -p icmp                              -j ACCEPT
      up iptables -A INPUT -i eno1.5 -p udp --sport 1194 --dport 25005    -j ACCEPT
      up iptables -A INPUT -i eno1.5                                      -j DROP
      down iptables --flush
