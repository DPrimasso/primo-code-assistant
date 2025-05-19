import { ApolloServer } from "apollo-server";
import dotenv from "dotenv";
import typeDefs from "./schema";
import resolvers from "./resolvers";

dotenv.config();

(async () => {
  const server = new ApolloServer({ typeDefs, resolvers });

  const { url } = await server.listen({ port: process.env.PORT || 4000 });
  // eslint-disable-next-line no-console
  console.log(`🚀  Server ready at ${url}`);
})();
