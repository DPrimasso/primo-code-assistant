import { v4 as uuidv4 } from "uuid";
import { users } from "../../data/store";
import { User } from "../../types";

const userResolvers = {
  Query: {
    users: () => users,
    user: (_: unknown, { id }: { id: string }) => users.find((u) => u.id === id),
  },
  Mutation: {
    createUser: (_: unknown, { name, email }: { name: string; email: string }): User => {
      const newUser: User = { id: uuidv4(), name, email };
      users.push(newUser);
      return newUser;
    },
    updateUser: (
      _: unknown,
      { id, name, email }: { id: string; name?: string; email?: string }
    ): User => {
      const user = users.find((u) => u.id === id);
      if (!user) {
        throw new Error("User not found");
      }
      if (name !== undefined) user.name = name;
      if (email !== undefined) user.email = email;
      return user;
    },
    deleteUser: (_: unknown, { id }: { id: string }): boolean => {
      const index = users.findIndex((u) => u.id === id);
      if (index === -1) {
        return false;
      }
      users.splice(index, 1);
      return true;
    },
  },
};

export default userResolvers;
