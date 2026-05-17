# Vagrantfile для локального серверного середовища TaskTracker API
Vagrant.configure("2") do |config|
  # Ubuntu 22.04 як базова серверна ОС
  config.vm.box = "ubuntu/jammy64"

  # Назва VM у VirtualBox
  config.vm.hostname = "tasktracker-server"

  # Фіксована host-only адреса для SSH і Ansible
  config.vm.network "private_network", ip: "192.168.56.10"

  # Проброс SSH порту через NAT
  # config.vm.network "forwarded_port", guest: 22, host: 2222, auto_correct: true

  # Налаштування VirtualBox
  config.vm.provider "virtualbox" do |vb|
    vb.name = "tasktracker-api-vm"
    vb.memory = 2048
    vb.cpus = 2
  end

  # Більший timeout, щоб VM встигла завантажитися
  config.vm.boot_timeout = 600
end