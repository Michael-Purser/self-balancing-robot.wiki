# Getting Started

## Note to the Reader
It is very possible that some information in these wikis is outdated or just plain wrong.
If you notice anything that needs fixing, and you are inclined to do something about it, do not hesitate to update the documentation (see the section [Modifying the wiki pages](#modifying-the-wiki-pages)).
Otherwise, open an issue so that someone else can have at look at it.
Thank you!

## System Requirements

This project comes with a Docker container that can be used for development ([see here](https://github.com/Michael-Purser/self_balancing_robot/wiki/docker_setup) for more information and setup instructions).
The container is already set up to meet the requirements listed below.

If you wish to contribute to this project using the Docker container, you can ignore this section and skip ahead to the [Developer Setup](#developer-setup) section.

However, if you want to develop directly on your host system, the requirements below should be met:

 - Ubuntu 18.04 LTS.
 - [ROS Melodic](https://wiki.ros.org/melodic).
   - Install `ros-melodic-desktop-full` to also install the necessary ROS packages to communicate with Gazebo.
 - [Gazebo](http://www.gazebosim.org/tutorials?tut=install_ubuntu&cat=install) 9.0.
   - Follow the step-by-step installation guide, and install both `gazebo9` and `libgazebo9-dev`.
 - [Catkin Tools](https://catkin-tools.readthedocs.io/en/latest/installing.html) 0.6.1.
 - [GCC](https://gcc.gnu.org/releases.html) 10.1 or newer.<br>
   A guide to updating GCC/G++ on linux systems can be found [here](https://azrael.digipen.edu/~mmead/www/mg/update-compilers/index.html).
 - [CMake](https://cmake.org/) 3.10.2 or newer.

## Developer Setup

1. **Choose a location for the repository**<br>
   Choose a location on your machine where to clone the repository.<br>
   This location will be called `<DIR>` in this guide.

2. **Clone the repository**<br>
   ```
   $ cd <DIR>
   $ mkdir -p ./self_balancing_robot/src/
   $ git clone git@github.com:Michael-Purser/self_balancing_robot.git ./self_balancing_robot/src/
   ```

   If `<DIR>` is owned by root, you additionally need to set the permissions for that directory (if `<DIR>` is owned by the user, you can ignore this step):
   ```
   $ sudo chmod 755 <DIR>/self_balancing_robot
   $ sudo chown $USER <DIR>/self_balancing_robot
   $ sudo chown :$USER <DIR>/self_balancing_robot
   ```

3. **Initialize, fetch and checkout the git submodules**<br>
   ```
   $ cd <DIR>/self_balancing_robot/src
   $ git submodule update --init --recursive
   ```

4. **Choose your development approach**<br>
   You can choose to develop within the Docker container provided with this project (recommended approach), or to develop directly on your host system.

   If you choose to use the Docker container, [see here](https://github.com/Michael-Purser/self_balancing_robot/blob/master/utils/docker/README.md) for instructions to set up the Docker container and develop using the container.

   If you wish to work on your host system instead, continue with steps 5 to 8 below.

5. **Initialize and build the workspace**<br>
   Execute the commands below to configure the catkin workspace:
   ```
   $ cd <DIR>/self_balancing_robot
   $ catkin config --extend /opt/ros/melodic --cmake-args -DCMAKE_BUILD_TYPE=RelWithDebInfo
   ```
   Explanation of the options:
    - `--extend /opt/ros/melodic`:
      - Extends the workspace to include the ROS melodic workspace.
    - `--cmake-args -DCMAKE_BUILD_TYPE=RelWithDebInfo`:
      - Builds the workspace in Release mode with Debug symbols instead of the default Debug mode. (See [here](https://cmake.org/pipermail/cmake/2001-October/002479.html) for information about the `RelDebWithInfo` mode.)

   Now initialize the workspace and build it:
   ```
   $ catkin init
   $ catkin build
   ```
   The build should succeed and create the `build/`, `devel/` and `logs/` directories within `<DIR>/self_balancing_robot/`.

6. **Automatically source the setup files**<br>
   In your `~/.bashrc` file, add the following lines:<br>
   *These must always be the bottom-most lines in your .bashrc file!*
   ```
   source <DIR>/self_balancing_robot/devel/setup.bash
   source <DIR>/self_balancing_robot/src/utils/scripts/setup.bash
   ```

   Verify the setup files are sourced by closing the current terminal, opening a new terminal and executing:
   ```
   $ echo $ROS_WORKSPACE
   ```
   This should return `<DIR>/self_balancing_robot/src`.

   You can now change to the project source directory by using the alias `roscd`.

7. **Install the package dependencies**<br>
   Package dependencies are not automatically installed when you clone the repository.

   In case you have not initialized rosdep yet, please run:
   ```
   sudo rosdep init
   ```

   To install the dependencies, open a new terminal or resource your `~/.bashrc` file, then enter the following commands:
   ```
   cd <DIR>/self_balancing_robot/
   rosdep update
   rosdep install --from-paths src --ignore-src -y
   ```

8. **Optional: Adapt the Gazebo configuration**<br>
   By default, Gazebo takes a long time to shutdown.
   For faster iteration, edit the file `/opt/ros/melodic/lib/python2.7/dist-packages/roslaunch/nodeprocess.py` and lower the TIMEOUT values in lines 57 and 58 (for example, you can change both to 0.5 seconds).

## Running the Code

1. Start a ROS master:
   ```
   $ roscore
   ```

2. In another terminal, start the teeterbot simulation with Gazebo:
   ```
   $ roslaunch teeterbot_gazebo teeterbot_empty_world.launch
   ```

3. In other terminals start your own packages (for example a motion controller, ...):
   ```
   $ roslaunch <package> <launch_file>.launch
   ```

## Modifying the Wiki Pages

In case you would like to contribute to the wiki pages, you can either modify them directly in your browser (using the Github UI) or you can modify them locally and push your changes once you are finished.

To modify the wiki pages locally, please follow the steps below:

1. **Clone the wiki repository**

   Due to how Github wikis work, wiki pages are located in another repository than the main self balancing robot code.
   Therefore you must also clone that repository.
   Make a subfolder `wiki` and clone the repository in there:

   ```
   $ mkdir <DIR>/self_balancing_robot/wiki
   $ cd <DIR>/self_balancing_robot/wiki
   $ git clone git@github.com:Michael-Purser/self_balancing_robot.wiki.git
   ```

2. **Making changes**

   To make changes to the wiki pages, create a new branch locally and make your changes in there.
   Once you are satisfied with your changes, rebase your branch on the newest master, **locally** merge your branch into the master branch, and push the updated master branch to the repository.

   (Github does not support Pull Requests for wiki pages, so we will have to do without here.
   **Please carefully check that everything is as you expect it to be before pushing a new version of the master branch.**)

   You can also push your local branch to the wiki repository, although you will not be able to view it in the browser UI.
   This can however be useful for backing up your work.
